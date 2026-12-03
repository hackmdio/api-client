//! Live E2E against a real HackMD API. Ignored by default; run with
//!
//! ```text
//! HACKMD_ACCESS_TOKEN=... cargo test --test live -- --ignored --test-threads=1
//! HACKMD_E2E_MUTATIONS=1 ... # also create/update/delete notes and folders
//! ```
//!
//! Use a dedicated account. Created notes go to trash; uploaded images may remain.

use hackmd_api::{
    ApiClient, ApiClientOptions, ApiError, Conditional, CreateFolderOptions, CreateNoteOptions,
    RetryOptions, UpdateNoteOptions,
};
use std::future::Future;
use std::sync::Arc;
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};
use std::{env, fs};

fn live_client() -> Option<ApiClient> {
    let token = env::var("HACKMD_ACCESS_TOKEN").unwrap_or_default();
    if token.trim().is_empty() {
        eprintln!("skipped: set HACKMD_ACCESS_TOKEN to run live tests");
        return None;
    }
    let endpoint = env::var("HACKMD_API_ENDPOINT")
        .ok()
        .filter(|e| !e.trim().is_empty());
    let options = ApiClientOptions {
        retry_options: Some(RetryOptions {
            max_retries: 2,
            base_delay: Duration::from_millis(250),
        }),
        ..Default::default()
    };
    Some(ApiClient::with_options(token.trim(), endpoint.as_deref(), Some(options)).unwrap())
}

fn mutations() -> bool {
    let enabled = env::var("HACKMD_E2E_MUTATIONS").as_deref() == Ok("1");
    if !enabled {
        eprintln!("skipped: set HACKMD_E2E_MUTATIONS=1 to enable writes");
    }
    enabled
}

fn unique(prefix: &str) -> String {
    let nanos = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .unwrap()
        .as_nanos();
    format!("{prefix}-{nanos}")
}

fn is_not_found(err: &ApiError) -> bool {
    matches!(err, ApiError::HttpResponse(e) if e.code == 404)
}

/// Polls `done` for up to 15 seconds; some writes are eventually consistent.
async fn wait_for<F, Fut>(what: &str, mut done: F)
where
    F: FnMut() -> Fut,
    Fut: Future<Output = bool>,
{
    let deadline = Instant::now() + Duration::from_secs(15);
    while !done().await {
        assert!(Instant::now() < deadline, "timed out waiting for {what}");
        tokio::time::sleep(Duration::from_millis(500)).await;
    }
}

#[tokio::test]
#[ignore = "live API; needs HACKMD_ACCESS_TOKEN"]
async fn live_reads() {
    let Some(client) = live_client() else { return };

    let me = client.get_me().await.unwrap();
    assert!(!me.user_path.is_empty());
    client.get_note_list().await.unwrap();
    client.get_teams().await.unwrap();
    client.get_history(Some(7)).await.unwrap();
    if env::var("HACKMD_E2E_FOLDERS").as_deref() != Ok("0") {
        client.get_folders().await.unwrap();
    }

    let missing = client.get_note("e2e-missing-note-id").await.unwrap_err();
    assert!(
        is_not_found(&missing),
        "want a 404 HttpResponse, got {missing:?}"
    );
}

#[tokio::test]
#[ignore = "live API; needs HACKMD_ACCESS_TOKEN and HACKMD_E2E_MUTATIONS=1"]
async fn live_note_lifecycle() {
    let Some(client) = live_client().map(Arc::new) else {
        return;
    };
    if !mutations() {
        return;
    }

    let title = unique("e2e-rust-note");
    let created = client
        .create_note(&CreateNoteOptions {
            title: Some(title.clone()),
            content: Some("# initial\n".to_string()),
            tags: vec!["e2e".to_string()],
            ..Default::default()
        })
        .await
        .unwrap();
    assert_eq!(created.partial_error(), None);
    let note_id = created.into_note().id;

    // Run the checks in a task so the note is deleted even when one panics.
    let checks = {
        let client = Arc::clone(&client);
        let note_id = note_id.clone();
        tokio::spawn(async move {
            let etag = match client.get_note_conditional(&note_id, None).await.unwrap() {
                Conditional::Modified { value, etag } => {
                    assert_eq!(value.title, title);
                    etag.expect("ETag header")
                }
                Conditional::NotModified => panic!("first read cannot be 304"),
            };
            assert!(matches!(
                client
                    .get_note_conditional(&note_id, Some(&etag))
                    .await
                    .unwrap(),
                Conditional::NotModified
            ));

            client
                .update_note(
                    &note_id,
                    &UpdateNoteOptions {
                        content: Some("# updated\n".to_string()),
                        description: Some(None),
                        ..Default::default()
                    },
                )
                .await
                .unwrap();
            wait_for("updated content", || async {
                matches!(client.get_note(&note_id).await, Ok(n) if n.content.contains("updated"))
            })
            .await;

            let image = fs::read(concat!(
                env!("CARGO_MANIFEST_DIR"),
                "/../nodejs/tests/fixtures/hackmd-cute-logo.png"
            ))
            .unwrap();
            let uploaded = client
                .upload_note_image(&note_id, image.into(), &format!("{title}.png"), "image/png")
                .await
                .unwrap();
            assert!(uploaded.data.link.starts_with("http"));
        })
    };
    let outcome = checks.await;

    if let Err(err) = client.delete_note(&note_id).await {
        assert!(is_not_found(&err), "delete: {err:?}");
    }
    if let Err(panic) = outcome {
        std::panic::resume_unwind(panic.into_panic());
    }
}

#[tokio::test]
#[ignore = "live API; needs HACKMD_ACCESS_TOKEN and HACKMD_E2E_MUTATIONS=1"]
async fn live_folder_lifecycle() {
    let Some(client) = live_client() else { return };
    if !mutations() || env::var("HACKMD_E2E_FOLDERS").as_deref() == Ok("0") {
        return;
    }

    let name = unique("e2e-rust-folder");
    let folder = client
        .create_folder(&CreateFolderOptions {
            name: Some(name.clone()),
            ..Default::default()
        })
        .await
        .unwrap();
    let fetched = client.get_folder(&folder.id).await;
    client.delete_folder(&folder.id).await.unwrap();
    assert_eq!(fetched.unwrap().name, name);

    // Folder deletes are eventually consistent: the folder stays listed for a second or two.
    wait_for("folder to disappear", || async {
        matches!(client.get_folders().await, Ok(list) if list.iter().all(|f| f.id != folder.id))
    })
    .await;
}
