//! Contract tests: each facade method sends the request the HackMD API
//! expects and decodes the documented response.

use hackmd_api::{
    ApiClient, ApiClientOptions, ApiError, ApiNoteFeatures, ApiNoteFeaturesEmojiReply, Conditional,
    CreateFolderOptions, CreateNoteOptions, ListVersionsOptions, PageOptions, RetryOptions,
    UpdateFolderOptions, UpdateNoteOptions,
};
use serde_json::json;
use std::time::Duration;
use wiremock::matchers::{body_json, header, header_regex, method, path, query_param};
use wiremock::{Mock, MockServer, Request, ResponseTemplate};

const TOKEN: &str = "test-token";
const AUTH: &str = "Bearer test-token";

fn note_json(team_path: Option<&str>, title: &str) -> serde_json::Value {
    json!({
        "id": "note-123",
        "title": title,
        "description": "",
        "tags": [],
        "lastChangedAt": 1_710_000_000_000i64,
        "createdAt": 1_710_000_000_000i64,
        "titleUpdatedAt": null,
        "tagsUpdatedAt": null,
        "lastChangeUser": null,
        "publishType": "edit",
        "publishedAt": null,
        "userPath": if team_path.is_some() { None::<&str> } else { Some("demo-user") },
        "teamPath": team_path,
        "permalink": null,
        "shortId": "short-123",
        "publishLink": "https://hackmd.io/note-123",
        "folderPaths": [],
        "readPermission": "owner",
        "writePermission": "owner",
    })
}

fn single_note_json(team_path: Option<&str>, title: &str, content: &str) -> serde_json::Value {
    let mut note = note_json(team_path, title);
    note["content"] = json!(content);
    note
}

fn folder_json(name: &str) -> serde_json::Value {
    json!({
        "id": "folder-1",
        "name": name,
        "description": null,
        "icon": null,
        "color": null,
        "parentFolderId": null,
        "createdAt": 1_710_000_000_000i64,
        "updatedAt": 1_710_000_000_000i64,
    })
}

fn client(server: &MockServer) -> ApiClient {
    ApiClient::with_base_url(TOKEN, &server.uri()).unwrap()
}

fn client_with_fast_retries(server: &MockServer, max_retries: u32) -> ApiClient {
    let options = ApiClientOptions {
        retry_options: Some(RetryOptions {
            max_retries,
            base_delay: Duration::from_millis(1),
        }),
        ..Default::default()
    };
    ApiClient::with_options(TOKEN, Some(&server.uri()), Some(options)).unwrap()
}

// --- notes ------------------------------------------------------------------

#[tokio::test]
async fn get_team_note_uses_team_note_endpoint() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/teams/platform-team/notes/note-123"))
        .and(header("authorization", AUTH))
        .respond_with(ResponseTemplate::new(200).set_body_json(single_note_json(
            Some("platform-team"),
            "Team Note",
            "# Team note",
        )))
        .mount(&server)
        .await;

    let note = client(&server)
        .get_team_note("platform-team", "note-123")
        .await
        .unwrap();

    assert_eq!(note.id, "note-123");
    assert_eq!(note.team_path.as_deref(), Some("platform-team"));
    assert_eq!(note.content, "# Team note");
    assert_eq!(note.created_at.timestamp_millis(), 1_710_000_000_000);
}

#[tokio::test]
async fn create_note_content_sends_json_string_body() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/notes"))
        .and(header("authorization", AUTH))
        .and(body_json(json!("# Markdown content")))
        .respond_with(ResponseTemplate::new(201).set_body_json(single_note_json(
            None,
            "Markdown Content Note",
            "# Markdown content",
        )))
        .mount(&server)
        .await;

    let result = client(&server)
        .create_note_content("# Markdown content")
        .await
        .unwrap();

    assert_eq!(result.partial_error(), None);
    let note = result.into_note();
    assert_eq!(note.title, "Markdown Content Note");
    assert_eq!(note.content, "# Markdown content");
}

#[tokio::test]
async fn create_note_serializes_note_features() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/notes"))
        .and(body_json(json!({
            "title": "Feature Note",
            "content": "# Feature note",
            "noteFeatures": { "emoji-reply": "signed_in_users" }
        })))
        .respond_with(ResponseTemplate::new(201).set_body_json(single_note_json(
            None,
            "Feature Note",
            "# Feature note",
        )))
        .mount(&server)
        .await;

    let payload = CreateNoteOptions {
        title: Some("Feature Note".to_string()),
        content: Some("# Feature note".to_string()),
        note_features: Some(ApiNoteFeatures {
            emoji_reply: Some(ApiNoteFeaturesEmojiReply::SignedInUsers),
            ..Default::default()
        }),
        ..Default::default()
    };

    let result = client(&server).create_note(&payload).await.unwrap();
    assert_eq!(result.note().title, "Feature Note");
}

#[tokio::test]
async fn create_note_multi_status_exposes_partial_error() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/notes"))
        .respond_with(ResponseTemplate::new(207).set_body_json(json!({
            "note": single_note_json(None, "Partial", "# Partial"),
            "error": "permalink already taken",
        })))
        .mount(&server)
        .await;

    let result = client(&server)
        .create_note(&CreateNoteOptions {
            permalink: Some("taken".to_string()),
            ..Default::default()
        })
        .await
        .unwrap();

    assert_eq!(result.partial_error(), Some("permalink already taken"));
    assert_eq!(result.into_note().title, "Partial");
}

#[tokio::test]
async fn create_team_note_content_sends_json_string_body() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/teams/platform-team/notes"))
        .and(body_json(json!("# Team Markdown content")))
        .respond_with(ResponseTemplate::new(201).set_body_json(single_note_json(
            Some("platform-team"),
            "Team Markdown Content Note",
            "# Team Markdown content",
        )))
        .mount(&server)
        .await;

    let note = client(&server)
        .create_team_note_content("platform-team", "# Team Markdown content")
        .await
        .unwrap()
        .into_note();

    assert_eq!(note.team_path.as_deref(), Some("platform-team"));
    assert_eq!(note.content, "# Team Markdown content");
}

#[tokio::test]
async fn update_note_accepts_latest_accepted_status() {
    let server = MockServer::start().await;
    Mock::given(method("PATCH"))
        .and(path("/notes/note-123"))
        .and(body_json(json!({ "content": "# Updated content" })))
        .respond_with(ResponseTemplate::new(202).set_body_json(json!({})))
        .mount(&server)
        .await;

    client(&server)
        .update_note_content("note-123", "# Updated content")
        .await
        .unwrap();
}

#[tokio::test]
async fn update_note_sends_null_to_clear_fields() {
    let server = MockServer::start().await;
    Mock::given(method("PATCH"))
        .and(path("/notes/note-123"))
        .and(body_json(
            json!({ "description": null, "parentFolderId": null }),
        ))
        .respond_with(ResponseTemplate::new(202))
        .mount(&server)
        .await;

    client(&server)
        .update_note(
            "note-123",
            &UpdateNoteOptions {
                description: Some(None),
                parent_folder_id: Some(None),
                ..Default::default()
            },
        )
        .await
        .unwrap();
}

#[tokio::test]
async fn undocumented_success_status_is_accepted() {
    // DELETE /notes/{id} documents 204; tolerate a 200 with a body too.
    let server = MockServer::start().await;
    Mock::given(method("DELETE"))
        .and(path("/notes/note-123"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({ "ok": true })))
        .mount(&server)
        .await;

    client(&server).delete_note("note-123").await.unwrap();
}

#[tokio::test]
async fn path_segments_are_percent_encoded() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/teams/my%20team/notes/a%2Fb"))
        .respond_with(ResponseTemplate::new(200).set_body_json(single_note_json(
            Some("my team"),
            "Encoded",
            "",
        )))
        .expect(1)
        .mount(&server)
        .await;

    client(&server)
        .get_team_note("my team", "a/b")
        .await
        .unwrap();
}

#[tokio::test]
async fn empty_identifiers_are_rejected_without_a_request() {
    let server = MockServer::start().await;
    Mock::given(wiremock::matchers::any())
        .respond_with(ResponseTemplate::new(500))
        .expect(0)
        .mount(&server)
        .await;

    let client = client(&server);
    for result in [
        client.get_note(" ").await.map(|_| ()),
        client.get_team_note("", "note").await.map(|_| ()),
        client.delete_folder("").await,
        client.ping_webhook("").await,
    ] {
        assert!(matches!(result, Err(ApiError::MissingRequiredArgument(_))));
    }
}

#[tokio::test]
async fn upload_note_image_sends_multipart_form() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/notes/note-123/images"))
        .and(header("authorization", AUTH))
        .and(header_regex(
            "content-type",
            "^multipart/form-data; boundary=",
        ))
        .respond_with(|request: &Request| {
            let body = String::from_utf8_lossy(&request.body);
            assert!(body.contains("name=\"image\""));
            assert!(body.contains("filename=\"cat.png\""));
            assert!(body.contains("PNGDATA"));
            ResponseTemplate::new(201)
                .set_body_json(json!({ "data": { "link": "https://i.example/cat.png" } }))
        })
        .mount(&server)
        .await;

    let response = client(&server)
        .upload_note_image(
            "note-123",
            bytes::Bytes::from_static(b"PNGDATA"),
            "cat.png",
            "image/png",
        )
        .await
        .unwrap();
    assert_eq!(response.data.link, "https://i.example/cat.png");
}

// --- user, folders ----------------------------------------------------------

#[tokio::test]
async fn get_history_sends_integer_limit() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/history"))
        .and(query_param("limit", "5"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!([note_json(None, "Recent")])))
        .mount(&server)
        .await;

    let history = client(&server).get_history(Some(5)).await.unwrap();
    assert_eq!(history[0].title, "Recent");
}

#[tokio::test]
async fn create_and_update_folder_bodies() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/folders"))
        .and(body_json(json!({ "name": "Docs", "color": "#FF6B6B" })))
        .respond_with(ResponseTemplate::new(201).set_body_json(folder_json("Docs")))
        .mount(&server)
        .await;
    Mock::given(method("PATCH"))
        .and(path("/teams/team-a/folders/folder-1"))
        .and(body_json(json!({ "icon": null, "parentFolderId": null })))
        .respond_with(ResponseTemplate::new(202))
        .mount(&server)
        .await;

    let client = client(&server);
    let folder = client
        .create_folder(&CreateFolderOptions {
            name: Some("Docs".to_string()),
            color: Some("#FF6B6B".to_string()),
            ..Default::default()
        })
        .await
        .unwrap();
    assert_eq!(folder.name, "Docs");

    client
        .update_team_folder(
            "team-a",
            "folder-1",
            &UpdateFolderOptions {
                icon: Some(None),
                parent_folder_id: Some(None),
                ..Default::default()
            },
        )
        .await
        .unwrap();
}

// --- versions, comments, trash, webhooks ------------------------------------

#[tokio::test]
async fn list_versions_sends_query_options() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/notes/note-123/versions"))
        .and(query_param("named_only", "true"))
        .and(query_param("page", "2"))
        .and(query_param("limit", "10"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({
            "data": [],
            "meta": { "total": 0, "total_pages": 0, "limit": 10, "page": 2 }
        })))
        .mount(&server)
        .await;

    client(&server)
        .list_versions(
            "note-123",
            &ListVersionsOptions {
                named_only: Some(true),
                page: Some(2),
                limit: Some(10),
                ..Default::default()
            },
        )
        .await
        .unwrap();
}

#[tokio::test]
async fn comment_paging_rejects_zero() {
    let server = MockServer::start().await;
    let error = client(&server)
        .list_note_comments(
            "note-123",
            &hackmd_api::ListNoteCommentsOptions {
                limit: Some(0),
                ..Default::default()
            },
        )
        .await
        .unwrap_err();
    assert!(matches!(error, ApiError::MissingRequiredArgument(_)));
}

#[tokio::test]
async fn restore_note_uses_trash_endpoint() {
    let server = MockServer::start().await;
    Mock::given(method("PUT"))
        .and(path("/trash/note-123/restore"))
        .respond_with(ResponseTemplate::new(204))
        .expect(1)
        .mount(&server)
        .await;

    client(&server).restore_note("note-123").await.unwrap();
}

#[tokio::test]
async fn webhook_deliveries_paging_and_export() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/webhooks/hook-1/deliveries"))
        .and(query_param("limit", "20"))
        .and(query_param("page", "1"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({
            "data": [],
            "meta": { "limit": 20, "page": 1, "total": 0, "totalPages": 0 }
        })))
        .mount(&server)
        .await;
    let ndjson = "{\"id\":\"d1\"}\n{\"id\":\"d2\"}\n";
    Mock::given(method("GET"))
        .and(path("/webhooks/hook-1/deliveries/export"))
        .respond_with(ResponseTemplate::new(200).set_body_raw(ndjson, "application/x-ndjson"))
        .mount(&server)
        .await;

    let client = client(&server);
    let page = client
        .list_webhook_deliveries(
            "hook-1",
            &PageOptions {
                limit: Some(20),
                page: Some(1),
            },
        )
        .await
        .unwrap();
    assert!(page.data.is_empty());

    let export = client.export_webhook_deliveries("hook-1").await.unwrap();
    assert_eq!(export, ndjson);
}

// --- errors and retries -----------------------------------------------------

#[tokio::test]
async fn error_keeps_body_out_of_the_message() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/me"))
        .respond_with(ResponseTemplate::new(401).set_body_string("private-note-body"))
        .mount(&server)
        .await;

    let error = client(&server).get_me().await.unwrap_err();
    let message = error.to_string();
    assert!(!message.contains("private-note-body"), "{message}");
    assert!(!message.contains(TOKEN), "{message}");
    match error {
        ApiError::HttpResponse(error) => {
            assert_eq!(error.code, 401);
            assert_eq!(error.body, "private-note-body");
        }
        error => panic!("expected HTTP response error, got {error:?}"),
    }
}

#[tokio::test]
async fn rate_limit_is_retried_then_succeeds() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/teams"))
        .respond_with(ResponseTemplate::new(429))
        .up_to_n_times(2)
        .expect(2)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path("/teams"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!([])))
        .expect(1)
        .mount(&server)
        .await;

    let teams = client_with_fast_retries(&server, 3)
        .get_teams()
        .await
        .unwrap();
    assert!(teams.is_empty());
}

#[tokio::test]
async fn rate_limit_stops_retrying_once_the_quota_is_used_up() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/teams"))
        .respond_with(
            ResponseTemplate::new(429)
                .insert_header("x-ratelimit-userlimit", "100")
                .insert_header("x-ratelimit-userremaining", "0")
                .insert_header("x-ratelimit-userreset", "1710000000"),
        )
        .expect(1)
        .mount(&server)
        .await;

    match client_with_fast_retries(&server, 3)
        .get_teams()
        .await
        .unwrap_err()
    {
        ApiError::TooManyRequests(error) => {
            assert_eq!(error.user_limit, Some(100));
            assert_eq!(error.user_remaining, Some(0));
            assert_eq!(error.reset_after, Some(1_710_000_000));
        }
        error => panic!("expected TooManyRequests, got {error:?}"),
    }
}

#[tokio::test]
async fn server_errors_map_to_internal_server() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/trash"))
        .respond_with(ResponseTemplate::new(503).set_body_string("maintenance"))
        .mount(&server)
        .await;

    match client_with_fast_retries(&server, 0)
        .list_trash()
        .await
        .unwrap_err()
    {
        ApiError::InternalServer(error) => {
            assert_eq!(error.code, 503);
            assert_eq!(error.body, "maintenance");
        }
        error => panic!("expected InternalServer, got {error:?}"),
    }
}

#[tokio::test]
async fn post_and_patch_are_never_retried() {
    let server = MockServer::start().await;
    for verb in ["POST", "PATCH"] {
        Mock::given(method(verb))
            .respond_with(ResponseTemplate::new(503))
            .expect(1)
            .mount(&server)
            .await;
    }
    let client = client_with_fast_retries(&server, 3);

    let created = client.create_note(&CreateNoteOptions::default()).await;
    assert!(matches!(created, Err(ApiError::InternalServer(_))));
    let updated = client
        .update_note("note-123", &UpdateNoteOptions::default())
        .await;
    assert!(matches!(updated, Err(ApiError::InternalServer(_))));
}

#[tokio::test]
async fn upload_is_never_retried() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/notes/note-123/images"))
        .respond_with(ResponseTemplate::new(503))
        .expect(1)
        .mount(&server)
        .await;

    let result = client_with_fast_retries(&server, 3)
        .upload_note_image(
            "note-123",
            bytes::Bytes::from_static(b"png"),
            "image.png",
            "image/png",
        )
        .await;
    assert!(matches!(result, Err(ApiError::InternalServer(_))));
}

#[tokio::test]
async fn delete_is_retried() {
    let server = MockServer::start().await;
    Mock::given(method("DELETE"))
        .and(path("/notes/note-123"))
        .respond_with(ResponseTemplate::new(503))
        .up_to_n_times(1)
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("DELETE"))
        .and(path("/notes/note-123"))
        .respond_with(ResponseTemplate::new(204))
        .expect(1)
        .mount(&server)
        .await;

    client_with_fast_retries(&server, 3)
        .delete_note("note-123")
        .await
        .unwrap();
}

#[tokio::test]
async fn conditional_note_reads_use_etags() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/notes/note-123"))
        .and(header("if-none-match", "W/\"one\""))
        .respond_with(ResponseTemplate::new(304).insert_header("etag", "W/\"one\""))
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path("/notes/note-123"))
        .respond_with(
            ResponseTemplate::new(200)
                .insert_header("etag", "W/\"one\"")
                .set_body_json(single_note_json(None, "Title", "Body")),
        )
        .expect(1)
        .mount(&server)
        .await;
    Mock::given(method("GET"))
        .and(path("/teams/docs/notes/note-123"))
        .and(header("if-none-match", "stale"))
        .respond_with(ResponseTemplate::new(200).set_body_json(single_note_json(
            Some("docs"),
            "Title",
            "Body",
        )))
        .expect(1)
        .mount(&server)
        .await;
    let client = client(&server);

    let etag = match client.get_note_conditional("note-123", None).await.unwrap() {
        Conditional::Modified { value, etag } => {
            assert_eq!(value.content, "Body");
            etag.expect("ETag header")
        }
        Conditional::NotModified => panic!("first read cannot be 304"),
    };
    assert_eq!(etag, "W/\"one\"");
    assert!(matches!(
        client
            .get_note_conditional("note-123", Some(&etag))
            .await
            .unwrap(),
        Conditional::NotModified
    ));
    assert!(matches!(
        client
            .get_team_note_conditional("docs", "note-123", Some("stale"))
            .await
            .unwrap(),
        Conditional::Modified { etag: None, .. }
    ));
}

#[tokio::test]
async fn unwrapped_errors_surface_as_reqwest_errors() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/me"))
        .respond_with(ResponseTemplate::new(404))
        .mount(&server)
        .await;

    let options = ApiClientOptions {
        wrap_response_errors: false,
        retry_options: None,
        ..Default::default()
    };
    let client = ApiClient::with_options(TOKEN, Some(&server.uri()), Some(options)).unwrap();
    match client.get_me().await.unwrap_err() {
        ApiError::Reqwest(error) => assert_eq!(error.status().map(|s| s.as_u16()), Some(404)),
        error => panic!("expected Reqwest error, got {error:?}"),
    }
}

#[tokio::test]
async fn raw_client_reaches_the_same_server() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/teams"))
        .and(header("authorization", AUTH))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!([])))
        .expect(1)
        .mount(&server)
        .await;

    let client = client(&server);
    let teams = client.raw().list_teams().await.unwrap().into_inner();
    assert!(teams.is_empty());
}

#[tokio::test]
async fn note_without_description_still_decodes() {
    let server = MockServer::start().await;
    let mut note = note_json(None, "No description");
    note.as_object_mut().unwrap().remove("description");
    Mock::given(method("GET"))
        .and(path("/notes"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!([note])))
        .mount(&server)
        .await;

    let notes = client(&server).get_note_list().await.unwrap();
    assert_eq!(notes[0].description, "");
}

#[tokio::test]
async fn webhook_export_accepts_undocumented_success_status() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/teams/team-a/webhooks/hook-1/deliveries/export"))
        .respond_with(
            ResponseTemplate::new(206).set_body_raw("{\"id\":\"d1\"}\n", "application/x-ndjson"),
        )
        .mount(&server)
        .await;

    let export = client(&server)
        .export_team_webhook_deliveries("team-a", "hook-1")
        .await
        .unwrap();
    assert_eq!(export, "{\"id\":\"d1\"}\n");
}
