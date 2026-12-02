//! Programmatic fixes applied to the vendored HackMD OpenAPI spec before it is
//! handed to progenitor.
//!
//! Every patch documents *why* it exists and fails loudly when the spec no
//! longer has the shape it expects, so an upstream spec change cannot silently
//! turn a patch into a no-op.

use anyhow::{bail, ensure, Context, Result};
use serde_json::{json, Map, Value};

/// Name of the synthetic component schema used for millisecond timestamps.
/// The generator replaces it with `crate::Timestamp`.
pub const TIMESTAMP_SCHEMA: &str = "Timestamp";

/// Operations removed from codegen and implemented by hand in the facade.
const HANDWRITTEN_OPERATIONS: &[&str] = &[
    // progenitor does not support `multipart/form-data` request bodies.
    "UploadNoteImage",
];

/// Component schemas replaced by handwritten types in the crate, with the exact
/// property set each handwritten type implements. If the spec adds or removes
/// a property, codegen fails so the handwritten type gets updated too.
///
/// These are request bodies with optional *and* nullable properties, where
/// "absent" (leave unchanged) and `null` (clear) mean different things. typify
/// collapses both into `Option<T>`; the handwritten types use
/// `Option<Option<T>>`.
pub const REPLACEMENTS: &[(&str, &str, &[&str])] = &[
    (
        "UpdateNoteOptions",
        "crate::UpdateNoteOptions",
        &[
            "content",
            "description",
            "parentFolderId",
            "permalink",
            "readPermission",
            "tags",
            "title",
            "writePermission",
        ],
    ),
    (
        "UpdateFolderOptions",
        "crate::UpdateFolderOptions",
        &["color", "description", "icon", "name", "parentFolderId"],
    ),
];

/// Plain `type: string` aliases that typify would turn into newtypes, making
/// request bodies awkward to build (`"Docs".to_string().into()`).
const STRING_ALIASES: &[&str] = &["FolderName", "FolderIconCodepoint", "FolderColorHex"];

pub fn apply(spec: &mut Value) -> Result<()> {
    drop_duplicate_user_teams(spec)?;
    default_note_description(spec)?;
    inline_string_aliases(spec)?;
    unify_components(spec, "Note", &["NoteType"])?;
    unify_components(
        spec,
        "CreateFolderOptions",
        &["CreateUserFolderBody", "CreateTeamFolderBody"],
    )?;
    unify_components(
        spec,
        "UpdateFolderOptions",
        &["UpdateUserFolderBody", "UpdateTeamFolderBody"],
    )?;
    name_request_body(
        spec,
        &["UpdateNote", "UpdateTeamNote"],
        None,
        "UpdateNoteOptions",
    )?;
    name_request_body(
        spec,
        &["CreateNote", "CreateTeamNote"],
        Some(0),
        "CreateNoteOptions",
    )?;
    name_request_body(
        spec,
        &["CreateNote", "CreateTeamNote"],
        None,
        "CreateNoteBody",
    )?;
    check_replacements(spec)?;
    integer_pagination_params(spec)?;
    allow_unknown_fields(spec)?;
    timestamps(spec)?;
    drop_handwritten_operations(spec)?;
    merge_multi_status_responses(spec)?;
    drop_error_responses(spec)?;
    Ok(())
}

fn schemas(spec: &mut Value) -> Result<&mut Map<String, Value>> {
    spec["components"]["schemas"]
        .as_object_mut()
        .context("components.schemas missing")
}

/// Every operation object in `paths`.
fn operations(spec: &mut Value) -> Result<Vec<&mut Map<String, Value>>> {
    let paths = spec["paths"].as_object_mut().context("paths missing")?;
    let mut out = Vec::new();
    for item in paths.values_mut() {
        let item = item.as_object_mut().context("path item is not an object")?;
        for op in item.values_mut() {
            if let Some(op) = op.as_object_mut() {
                if op.contains_key("responses") {
                    out.push(op);
                }
            }
        }
    }
    Ok(out)
}

/// `User` declares both `teams` and `Teams`, which map to the same Rust field
/// name. `Teams` is a legacy alias of `teams`.
fn drop_duplicate_user_teams(spec: &mut Value) -> Result<()> {
    let user = schemas(spec)?
        .get_mut("User")
        .and_then(|s| s["properties"].as_object_mut())
        .context("User.properties missing")?;
    if user.remove("Teams").is_none() {
        bail!("patch drop_duplicate_user_teams: User.Teams no longer exists; remove this patch");
    }
    Ok(())
}

/// The spec marks most objects `additionalProperties: false`, which typify
/// turns into `#[serde(deny_unknown_fields)]`. A client must keep working when
/// the server adds a field, so drop the restriction everywhere.
fn allow_unknown_fields(spec: &mut Value) -> Result<()> {
    fn walk(node: &mut Value, count: &mut usize) {
        match node {
            Value::Object(map) => {
                if map.get("additionalProperties") == Some(&Value::Bool(false)) {
                    map.remove("additionalProperties");
                    *count += 1;
                }
                map.values_mut().for_each(|v| walk(v, count));
            }
            Value::Array(items) => items.iter_mut().for_each(|v| walk(v, count)),
            _ => {}
        }
    }
    let mut count = 0;
    walk(spec, &mut count);
    ensure!(
        count > 0,
        "patch allow_unknown_fields matched nothing; remove this patch"
    );
    Ok(())
}

/// HackMD encodes timestamps as `number` milliseconds since the Unix epoch.
/// Point every `*At` number property at a shared `Timestamp` schema so the
/// generator can map it to `crate::Timestamp` (a `DateTime<Utc>` wrapper).
fn timestamps(spec: &mut Value) -> Result<()> {
    fn walk(node: &mut Value, count: &mut usize) {
        match node {
            Value::Object(map) => {
                if let Some(Value::Object(props)) = map.get_mut("properties") {
                    for (name, prop) in props.iter_mut() {
                        let is_number = prop["type"] == "number";
                        if name.ends_with("At") && is_number {
                            let reference = json!({
                                "$ref": format!("#/components/schemas/{TIMESTAMP_SCHEMA}")
                            });
                            *prop = if prop["nullable"] == true {
                                json!({ "allOf": [reference], "nullable": true })
                            } else {
                                reference
                            };
                            *count += 1;
                        }
                    }
                }
                map.values_mut().for_each(|v| walk(v, count));
            }
            Value::Array(items) => items.iter_mut().for_each(|v| walk(v, count)),
            _ => {}
        }
    }
    let mut count = 0;
    walk(&mut spec["components"]["schemas"], &mut count);
    ensure!(
        count > 0,
        "patch timestamps matched nothing; remove this patch"
    );
    schemas(spec)?.insert(
        TIMESTAMP_SCHEMA.to_string(),
        json!({
            "type": "number",
            "format": "double",
            "description": "Unix timestamp in milliseconds."
        }),
    );
    Ok(())
}

fn drop_handwritten_operations(spec: &mut Value) -> Result<()> {
    for id in HANDWRITTEN_OPERATIONS {
        let paths = spec["paths"].as_object_mut().context("paths missing")?;
        let mut found = false;
        for item in paths.values_mut() {
            let Some(item) = item.as_object_mut() else {
                continue;
            };
            item.retain(|_, op| {
                let matches = op["operationId"] == *id;
                found |= matches;
                !matches
            });
        }
        ensure!(found, "patch drop_handwritten_operations: {id} not found");
    }
    Ok(())
}

/// Some operations answer `207 Multi-Status` with a different schema than the
/// primary 2xx response. progenitor supports a single success type, so both
/// statuses get the same `anyOf` schema (multi-status variant first because it
/// has strictly more required fields); the facade tells them apart.
fn merge_multi_status_responses(spec: &mut Value) -> Result<()> {
    let mut merged = 0;
    let mut named = Vec::new();
    for op in operations(spec)? {
        let responses = op["responses"].as_object_mut().context("responses")?;
        let Some(multi) = responses.get("207").map(json_schema).transpose()? else {
            continue;
        };
        let primary_code = responses
            .keys()
            .find(|c| c.starts_with('2') && *c != "207")
            .cloned()
            .context("207 without a primary 2xx response")?;
        let primary = json_schema(&responses[&primary_code])?;
        if primary == multi {
            // Same schema for both statuses: nothing for progenitor to reconcile.
            continue;
        }
        // `CreateNoteMultiStatusResponse` -> `CreateNoteResult`, shared by every
        // operation with the same pair of responses.
        let multi_name = multi["$ref"]
            .as_str()
            .and_then(|r| r.rsplit('/').next())
            .and_then(|n| n.strip_suffix("MultiStatusResponse"))
            .context("207 response is not a `*MultiStatusResponse` component")?;
        let name = format!("{multi_name}Result");
        let schema = json!({ "anyOf": [multi, primary] });
        for code in [primary_code.as_str(), "207"] {
            responses.get_mut(code).unwrap()["content"]["application/json"]["schema"] =
                schema_ref(&name);
        }
        named.push((name, schema));
        merged += 1;
    }
    ensure!(
        merged > 0,
        "patch merge_multi_status_responses matched nothing"
    );
    for (name, schema) in named {
        if let Some(existing) = schemas(spec)?.get(&name) {
            ensure!(
                *existing == schema,
                "conflicting multi-status schemas for {name}"
            );
        }
        schemas(spec)?.insert(name, schema);
    }
    Ok(())
}

fn json_schema(response: &Value) -> Result<Value> {
    response["content"]["application/json"]["schema"]
        .as_object()
        .map(|s| Value::Object(s.clone()))
        .context("response without application/json schema")
}

/// Error responses use a different schema per status code, which progenitor
/// cannot express. Removing them makes every non-2xx status surface as
/// `Error::UnexpectedResponse(reqwest::Response)`, which the facade maps to
/// `ApiError` using the status, rate-limit headers and body. The error schemas
/// themselves stay in `components` so users can still deserialize them.
fn drop_error_responses(spec: &mut Value) -> Result<()> {
    let mut dropped = 0;
    for op in operations(spec)? {
        let responses = op["responses"].as_object_mut().context("responses")?;
        let before = responses.len();
        responses.retain(|code, _| code.starts_with('2'));
        dropped += before - responses.len();
    }
    ensure!(dropped > 0, "patch drop_error_responses matched nothing");
    Ok(())
}

fn schema_ref(name: &str) -> Value {
    json!({ "$ref": format!("#/components/schemas/{name}") })
}

/// Rewrite every `$ref` to component `from` so it points at `to`.
fn rewrite_refs(node: &mut Value, from: &str, to: &str) -> usize {
    let from = format!("#/components/schemas/{from}");
    let to = format!("#/components/schemas/{to}");
    fn walk(node: &mut Value, from: &str, to: &str, count: &mut usize) {
        match node {
            Value::Object(map) => {
                if map.get("$ref").and_then(Value::as_str) == Some(from) {
                    map.insert("$ref".into(), Value::String(to.to_string()));
                    *count += 1;
                }
                map.values_mut().for_each(|v| walk(v, from, to, count));
            }
            Value::Array(items) => items.iter_mut().for_each(|v| walk(v, from, to, count)),
            _ => {}
        }
    }
    let mut count = 0;
    walk(node, &from, &to, &mut count);
    count
}

/// Copy of a schema without `description`s, for structural comparison.
fn without_descriptions(node: &Value) -> Value {
    match node {
        Value::Object(map) => Value::Object(
            map.iter()
                .filter(|(k, _)| *k != "description")
                .map(|(k, v)| (k.clone(), without_descriptions(v)))
                .collect(),
        ),
        Value::Array(items) => Value::Array(items.iter().map(without_descriptions).collect()),
        other => other.clone(),
    }
}

/// Replace each `$ref` to a plain string alias with the alias itself.
fn inline_string_aliases(spec: &mut Value) -> Result<()> {
    for alias in STRING_ALIASES {
        let schema = schemas(spec)?
            .remove(*alias)
            .with_context(|| format!("patch inline_string_aliases: {alias} not found"))?;
        ensure!(
            schema["type"] == "string"
                && schema.get("enum").is_none()
                && schema.get("pattern").is_none(),
            "patch inline_string_aliases: {alias} is no longer a plain string"
        );
        let target = format!("#/components/schemas/{alias}");
        fn walk(node: &mut Value, target: &str, schema: &Value) {
            match node {
                Value::Object(map) => {
                    if map.get("$ref").and_then(Value::as_str) == Some(target) {
                        *node = schema.clone();
                        return;
                    }
                    map.values_mut().for_each(|v| walk(v, target, schema));
                }
                Value::Array(items) => items.iter_mut().for_each(|v| walk(v, target, schema)),
                _ => {}
            }
        }
        walk(spec, &target, &schema);
    }
    Ok(())
}

/// Merge structurally identical component schemas (ignoring descriptions)
/// into a single component named `name`, so user and team operations share
/// one Rust type.
fn unify_components(spec: &mut Value, name: &str, sources: &[&str]) -> Result<()> {
    let first = schemas(spec)?
        .get(sources[0])
        .cloned()
        .with_context(|| format!("patch unify_components: {} not found", sources[0]))?;
    for source in sources {
        let schema = schemas(spec)?
            .remove(*source)
            .with_context(|| format!("patch unify_components: {source} not found"))?;
        ensure!(
            without_descriptions(&schema) == without_descriptions(&first),
            "patch unify_components: {source} differs from {}; they can no longer share {name}",
            sources[0]
        );
        rewrite_refs(spec, source, name);
    }
    schemas(spec)?.insert(name.to_string(), first);
    Ok(())
}

/// Move the inline request body schema of `operation_ids` (or its `anyOf`
/// variant at `variant`) into a component named `name`. All operations must
/// carry the same schema, ignoring descriptions.
fn name_request_body(
    spec: &mut Value,
    operation_ids: &[&str],
    variant: Option<usize>,
    name: &str,
) -> Result<()> {
    let mut shared: Option<Value> = None;
    for op in operations(spec)? {
        let id = op["operationId"].as_str().unwrap_or_default().to_string();
        if !operation_ids.contains(&id.as_str()) {
            continue;
        }
        let mut slot = &mut op["requestBody"]["content"]["application/json"]["schema"];
        if let Some(index) = variant {
            slot = &mut slot["anyOf"][index];
        }
        ensure!(
            slot.is_object() && slot.get("$ref").is_none(),
            "patch name_request_body: {id} has no inline schema to name {name}"
        );
        let schema = std::mem::replace(slot, schema_ref(name));
        match &shared {
            None => shared = Some(schema),
            Some(existing) => ensure!(
                without_descriptions(existing) == without_descriptions(&schema),
                "patch name_request_body: {id} body differs; cannot share {name}"
            ),
        }
    }
    let schema =
        shared.with_context(|| format!("patch name_request_body: no operation for {name}"))?;
    schemas(spec)?.insert(name.to_string(), schema);
    Ok(())
}

fn check_replacements(spec: &mut Value) -> Result<()> {
    for (name, _, expected) in REPLACEMENTS {
        let schema = schemas(spec)?
            .get(*name)
            .with_context(|| format!("replacement target {name} not found"))?;
        let mut actual: Vec<&str> = schema["properties"]
            .as_object()
            .context("replacement target without properties")?
            .keys()
            .map(String::as_str)
            .collect();
        actual.sort_unstable();
        ensure!(
            actual == *expected,
            "spec changed the properties of {name}: expected {expected:?}, got {actual:?}. \
             Update the handwritten type and REPLACEMENTS."
        );
    }
    Ok(())
}

/// `limit`/`page` query parameters typed `number` would be sent as `limit=5.0`.
/// They are positive counts, so type them as such.
fn integer_pagination_params(spec: &mut Value) -> Result<()> {
    let mut count = 0;
    for op in operations(spec)? {
        let Some(params) = op.get_mut("parameters").and_then(Value::as_array_mut) else {
            continue;
        };
        for param in params {
            let is_pagination = matches!(param["name"].as_str(), Some("limit" | "page"));
            if param["in"] == "query" && is_pagination && param["schema"]["type"] == "number" {
                let schema = param["schema"].as_object_mut().unwrap();
                schema.insert("type".into(), json!("integer"));
                schema.insert("format".into(), json!("int32"));
                schema.insert("minimum".into(), json!(1));
                count += 1;
            }
        }
    }
    ensure!(
        count > 0,
        "patch integer_pagination_params matched nothing; remove this patch"
    );
    Ok(())
}

/// The spec marks `description` as required on notes, but 0.3 of this crate
/// tolerated it being absent (`#[serde(default)]`). Keep that: a single note
/// without the field must not fail a whole list call. Making it optional with
/// a default keeps the Rust type `String`.
fn default_note_description(spec: &mut Value) -> Result<()> {
    for name in ["Note", "NoteType", "SingleNote"] {
        let schema = schemas(spec)?
            .get_mut(name)
            .with_context(|| format!("patch default_note_description: {name} not found"))?;
        let required = schema["required"]
            .as_array_mut()
            .with_context(|| format!("{name}.required missing"))?;
        let before = required.len();
        required.retain(|field| field != "description");
        ensure!(
            required.len() < before,
            "patch default_note_description: {name}.description is no longer required"
        );
        let description = &mut schema["properties"]["description"];
        ensure!(
            description["type"] == "string" && description.get("nullable").is_none(),
            "patch default_note_description: {name}.description is no longer a plain string"
        );
        description["default"] = json!("");
    }
    Ok(())
}
