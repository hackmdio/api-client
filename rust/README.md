# hackmd-api (Rust)

> **Experimental.** Not yet published to crates.io under this name. The API may change.

A Rust client for the [HackMD API](https://api.hackmd.io/v1/docs), generated with
[progenitor](https://github.com/oxidecomputer/progenitor) from the
[OpenAPI spec](../spec/hackmd-openapi.json) shared by every client in this repository.
It started as [hackmd-api-client-rs](https://github.com/EastSun5566/hackmd-api-client-rs).

Create an access token in the [developer portal](https://hackmd.io/@docs/developer-portal).

## Features

- All HackMD v1 endpoints: user, notes, folders, teams, trash, versions, comments, webhooks
- Async with `tokio`
- Retries with exponential backoff for GET, PUT and DELETE (POST and PATCH are never retried)
- Conditional note reads with ETags
- Typed requests, responses and errors

## Installation

```bash
cargo add hackmd-api
```

## Quick Start

```rust
use hackmd_api::{ApiClient, CreateNoteOptions};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = ApiClient::new(&std::env::var("HACKMD_ACCESS_TOKEN")?)?;

    let user = client.get_me().await?;
    println!("User: {}", user.name);

    let note = client
        .create_note(&CreateNoteOptions {
            title: Some("My First Note".to_string()),
            content: Some("# Hello World".to_string()),
            ..Default::default()
        })
        .await?
        .into_note();
    println!("Created note: {}", note.id);

    Ok(())
}
```

## Configuration

```rust
use hackmd_api::{ApiClient, ApiClientOptions, RetryOptions};
use std::time::Duration;

let options = ApiClientOptions {
    wrap_response_errors: true, // map non-2xx responses to ApiError variants
    timeout: Some(Duration::from_secs(30)),
    retry_options: Some(RetryOptions {
        max_retries: 3, // GET/PUT/DELETE after 429, 5xx and connection errors
        base_delay: Duration::from_millis(100),
    }),
};

let client = ApiClient::with_options(&token, None, Some(options))?;

// Self-hosted HackMD
let client = ApiClient::with_base_url(&token, "https://your-hackmd.example/api/v1")?;
```

## API Methods

### User

- `get_me()`
- `get_history(limit)`

### Notes

- `get_note_list()`
- `get_note(note_id)`
- `get_note_conditional(note_id, etag)` - `Conditional::NotModified` on 304, otherwise the note and its ETag
- `create_note(options)`
- `create_note_content(content)` - create from a Markdown string
- `update_note(note_id, options)`
- `update_note_content(note_id, content)`
- `delete_note(note_id)`
- `upload_note_image(note_id, image_bytes, file_name, mime_type)`

`create_note` returns a `CreateNoteResult`. If some options could not be applied (HTTP 207), `partial_error()` says why:

```rust
let result = client.create_note(&options).await?;
if let Some(reason) = result.partial_error() {
    eprintln!("created with warnings: {reason}");
}
let note = result.into_note();
```

### Folders

- `get_folders()`
- `create_folder(options)`
- `get_folder(folder_id)`
- `update_folder(folder_id, options)`
- `delete_folder(folder_id)`
- `get_folder_order()`
- `update_folder_order(options)`

### Teams

- `get_teams()`
- `get_team_notes(team_path)`
- `get_team_note(team_path, note_id)`
- `get_team_note_conditional(team_path, note_id, etag)`
- `create_team_note(team_path, options)`
- `create_team_note_content(team_path, content)`
- `update_team_note(team_path, note_id, options)`
- `update_team_note_content(team_path, note_id, content)`
- `delete_team_note(team_path, note_id)`
- `get_team_folders(team_path)`
- `create_team_folder(team_path, options)`
- `get_team_folder(team_path, folder_id)`
- `update_team_folder(team_path, folder_id, options)`
- `delete_team_folder(team_path, folder_id)`
- `get_team_folder_order(team_path)`
- `update_team_folder_order(team_path, options)`
- `list_team_trash(team_path)`

### Trash

- `list_trash()`
- `restore_note(note_id)`
- `batch_restore(body)`

### Versions

- `list_versions(note_id, options)`
- `create_version(note_id, body)`
- `update_version(note_id, body)`
- `compare_versions(note_id, base, target)`
- `get_version(note_id, version_id)`

### Comments

- `list_note_comments(note_id, options)`
- `get_note_comment(note_id, comment_id)`
- `resolve_note_comment(note_id, comment_id)`
- `unresolve_note_comment(note_id, comment_id)`

### Webhooks

- `list_webhooks()`
- `create_webhook(body)`
- `get_webhook(hook_id)`
- `update_webhook(hook_id, body)`
- `delete_webhook(hook_id)`
- `ping_webhook(hook_id)`
- `list_webhook_deliveries(hook_id, options)`
- `get_webhook_delivery(hook_id, delivery_id)`
- `export_webhook_deliveries(hook_id)` - NDJSON as a `String`

Team webhooks take `team_path` first: `list_team_webhooks`, `create_team_webhook`, `get_team_webhook`, `update_team_webhook`, `delete_team_webhook`, `ping_team_webhook`, `list_team_webhook_deliveries`, `get_team_webhook_delivery`, `export_team_webhook_deliveries`.

### Low-level client

`client.raw()` returns the generated client, with every parameter from the spec (no retries or error mapping):

```rust
let teams = client.raw().list_teams().await?.into_inner();
```

## Conditional reads

```rust
use hackmd_api::Conditional;

let mut etag = None;
match client.get_note_conditional(note_id, etag.as_deref()).await? {
    Conditional::Modified { value, etag: new_etag } => {
        println!("{}", value.content);
        etag = new_etag;
    }
    Conditional::NotModified => {} // keep the cached note
}
```

## Error Handling

```rust
use hackmd_api::ApiError;

match client.get_me().await {
    Ok(user) => println!("User: {}", user.name),
    Err(ApiError::TooManyRequests(err)) => {
        println!("Rate limited: {:?}/{:?} remaining", err.user_remaining, err.user_limit);
    }
    Err(ApiError::InternalServer(err)) => println!("Server error: {}", err.message),
    Err(ApiError::HttpResponse(err)) => println!("HTTP {}: {}", err.code, err.body),
    Err(err) => println!("Error: {err}"),
}
```

Error messages never include the response body, so they are safe to log. The body is in the
error's `body` field. Retries stop early when `x-ratelimit-userremaining` reaches 0.

## Types

Types are generated from the spec and exported at the crate root.

- Timestamps are `Timestamp`, which dereferences to `chrono::DateTime<Utc>`.
- In `UpdateNoteOptions` and `UpdateFolderOptions`, `None` keeps a field, `Some(None)` clears it, `Some(Some(v))` sets it.

## Migrating from hackmd-api-client-rs 0.4

- Crate renamed: `hackmd-api-client-rs` → `hackmd-api`, `hackmd_api_client_rs::` → `hackmd_api::`
- POST and PATCH requests (creates, updates, pings, uploads) are no longer retried
- Retries wait `base_delay * 2^n` from the first retry (was `base_delay * 2^(n-1)`)
- Error messages no longer include the response body; read the new `body` field
- `TooManyRequestsError::user_limit` and `user_remaining` are `Option<u32>` (`None` when the header is missing)
- `add_notes_to_folder`, `add_notes_to_team_folder` and `get_trash_note` are not available until the shared spec includes them

## Migrating from 0.3

- `SingleNote` is flat: `note.note.title` → `note.title`
- `create_note*` returns `CreateNoteResult`: use `.into_note()`
- `UpdateNoteOptions::description` and `parent_folder_id` are `Option<Option<String>>`
- `NoteFeatures` is a typed struct (`ApiNoteFeatures`)
- Timestamps are `Timestamp`
- Nullable fields follow the spec, e.g. `Team::owner_id` is `Option<String>`
- `reqwest` 0.13, MSRV Rust 1.88

## Examples

```bash
export HACKMD_ACCESS_TOKEN=<YOUR_ACCESS_TOKEN>
cargo run --example basic_usage
cargo run --example advanced_usage
```

## Development

Generated code lives in `src/generated/` and is committed. Run from `rust/`:

```bash
just codegen   # regenerate src/generated/ from ../spec/hackmd-openapi.json
just check     # fmt, clippy, tests, examples, docs
```

Download a newer spec with `just spec-pull` from the repository root; it is shared by every
client. Spec fixes applied before generation are in `xtask/src/patches.rs`. CI fails if the
generated code is out of date.

Live E2E tests in `tests/live.rs` are ignored by default:

```bash
HACKMD_ACCESS_TOKEN=... cargo test --test live -- --ignored --test-threads=1                        # read-only
HACKMD_ACCESS_TOKEN=... HACKMD_E2E_MUTATIONS=1 cargo test --test live -- --ignored --test-threads=1 # writes
```

Use a dedicated account. Deleted notes stay in trash, and uploaded images may remain.

Publishing is not set up yet. Releases will use `rust-v*` tags.
