use hackmd_api::{
    ApiClient, ApiClientOptions, CommentPermissionType, CreateFolderOptions, CreateNoteOptions,
    NotePermissionRole, RetryOptions, UpdateNoteOptions,
};
use std::{env, error, io, time};

fn read_access_token() -> Result<String, io::Error> {
    env::var("HACKMD_ACCESS_TOKEN").map_err(|_| {
        io::Error::new(
            io::ErrorKind::NotFound,
            "Set HACKMD_ACCESS_TOKEN before running this example",
        )
    })
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn error::Error>> {
    let access_token = read_access_token()?;
    let options = ApiClientOptions {
        wrap_response_errors: true,
        timeout: Some(time::Duration::from_secs(30)),
        retry_options: Some(RetryOptions {
            max_retries: 3,
            base_delay: time::Duration::from_millis(200),
        }),
    };

    let client = ApiClient::with_options(&access_token, None, Some(options))?;

    println!("=== HackMD API Client Advanced Example ===\n");

    println!("📋 Getting user information...");
    let user = client.get_me().await?;
    println!(
        "✅ User: {} ({})",
        user.name,
        user.email.unwrap_or("no email".to_string())
    );
    println!("   Path: {}", user.user_path);
    println!("   Teams: {}", user.teams.len());
    for team in &user.teams {
        println!("     - {} ({})", team.name, team.path);
    }

    println!();

    println!("📝 Creating a new note...");
    let note_options = CreateNoteOptions {
        title: Some("Advanced Rust Example".to_string()),
        content: Some("# Advanced HackMD Rust Client Example\n\n## Features\n\n- ✅ Async/await support\n- ✅ Retry mechanism with exponential backoff\n- ✅ Comprehensive error handling\n- ✅ Type-safe API\n\n## Code\n\n```rust\nlet client = ApiClient::new(\"token\")?;\nlet user = client.get_me().await?;\nprintln!(\"Hello, {}!\", user.name);\n```\n\nThis note was created using the Rust HackMD API client! 🦀".to_string()),
        read_permission: Some(NotePermissionRole::SignedIn),
        write_permission: Some(NotePermissionRole::Owner),
        comment_permission: Some(CommentPermissionType::Owners),
        permalink: Some(format!("rust-example-{}", chrono::Utc::now().timestamp())),
        ..Default::default()
    };

    let created = client.create_note(&note_options).await?;
    if let Some(reason) = created.partial_error() {
        // 207 Multi-Status: the note exists, but some options were not applied.
        println!("⚠️  Note created with warnings: {reason}");
    }
    let created_note = created.into_note();
    println!(
        "✅ Created note: {} (ID: {})",
        created_note.title, created_note.id
    );
    println!("   Short ID: {}", created_note.short_id);
    println!("   Publish Link: {}", created_note.publish_link);

    println!();

    println!("✏️  Updating note content...");
    let updated_content = format!(
        "{}\n\n## Update\n\nThis content was updated at {} using the Rust API client.\n\n### Statistics\n\n- Original content length: {} characters\n- Update timestamp: {}\n- API client: hackmd-api-client-rs v{}",
        created_note.content,
        chrono::Utc::now().format("%Y-%m-%d %H:%M:%S UTC"),
        created_note.content.len(),
        chrono::Utc::now().timestamp(),
        env!("CARGO_PKG_VERSION")
    );

    client
        .update_note_content(&created_note.id, &updated_content)
        .await?;
    println!("✅ Note content updated successfully");

    println!();

    println!("🔒 Updating note permissions...");
    let permission_update = UpdateNoteOptions {
        read_permission: Some(NotePermissionRole::Guest),
        write_permission: Some(NotePermissionRole::SignedIn),
        ..Default::default()
    };

    client
        .update_note(&created_note.id, &permission_update)
        .await?;
    println!("✅ Note permissions updated successfully");

    println!();

    println!("🔍 Fetching updated note...");
    let note = client.get_note(&created_note.id).await?;
    println!("✅ Fetched note: {}", note.title);
    println!("   Content length: {} characters", note.content.len());
    println!("   Read permission: {:?}", note.read_permission);
    println!("   Write permission: {:?}", note.write_permission);
    println!("   Last changed: {}", note.last_changed_at);

    println!();

    println!("📚 Getting note list...");
    let notes = client.get_note_list().await?;
    println!("✅ Found {} notes", notes.len());
    println!("   Recent notes:");
    for note in notes.iter().take(5) {
        println!("     - {} ({})", note.title, note.short_id);
        println!("       Tags: {}", note.tags.join(", "));
        println!("       Last changed: {}", note.last_changed_at);
    }

    println!();

    println!("📁 Creating a temporary personal folder...");
    let temporary_folder = client
        .create_folder(&CreateFolderOptions {
            name: Some(format!(
                "rust-example-folder-{}",
                chrono::Utc::now().timestamp()
            )),
            description: Some("Created by the advanced Rust example".to_string()),
            icon: Some("1F4C1".to_string()),
            color: Some("#4F46E5".to_string()),
            ..Default::default()
        })
        .await?;
    println!(
        "✅ Created folder: {} ({})",
        temporary_folder.name, temporary_folder.id
    );

    println!("📂 Getting personal folders...");
    let folders = client.get_folders().await?;
    println!("✅ Found {} personal folders", folders.len());
    for folder in folders.iter().take(5) {
        println!("     - {} ({})", folder.name, folder.id);
    }

    println!("🧹 Deleting temporary personal folder...");
    client.delete_folder(&temporary_folder.id).await?;
    println!("✅ Temporary folder deleted");

    println!();

    println!("👥 Getting teams...");
    let teams = client.get_teams().await?;
    if teams.is_empty() {
        println!("ℹ️  No teams found");
    } else {
        println!("✅ Found {} teams", teams.len());
        for team in &teams {
            println!("   - Team: {} ({})", team.name, team.path);
            println!(
                "     Description: {}",
                team.description.as_deref().unwrap_or("")
            );

            match client.get_team_notes(&team.path).await {
                Ok(team_notes) => {
                    println!("     Notes: {} notes", team_notes.len());
                    for note in team_notes.iter().take(3) {
                        println!("       - {}", note.title);
                    }
                }
                Err(error) => eprintln!("     ❌ Error getting team notes: {:?}", error),
            }

            match client.get_team_folders(&team.path).await {
                Ok(team_folders) => {
                    println!("     Folders: {} folders", team_folders.len());
                    for folder in team_folders.iter().take(3) {
                        println!("       📁 {}", folder.name);
                    }
                }
                Err(error) => eprintln!("     ❌ Error getting team folders: {:?}", error),
            }
        }
    }

    println!("\n🎉 Advanced example completed!");
    println!("   Created note ID: {}", created_note.id);
    println!("   View at: {}", created_note.publish_link);

    Ok(())
}
