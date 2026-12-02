# hackmd-api (Python)

> **Experimental.** Not yet published to PyPI. The API may change.

Python client for the [HackMD API](https://api.hackmd.io/v1/docs), generated from the
[OpenAPI spec](../spec/hackmd-openapi.json) with
[openapi-python-client](https://github.com/openapi-generators/openapi-python-client).
Create an access token in the [developer portal](https://hackmd.io/@docs/developer-portal).

## Install

```bash
pip install hackmd-api   # once published; for now: pip install ./python
```

Requires Python 3.11+.

## Usage

```python
import os
from hackmd_api import API, models

with API(os.environ["HACKMD_ACCESS_TOKEN"]) as api:
    me = api.get_me()
    note = api.create_note(body=models.CreateNoteBodyType0(title="Hello", content="# Hi"))
    api.update_note(note.id, body=models.UpdateNoteBody(content="# Updated"))
    for item in api.list_notes():
        print(item.id, item.title)
```

`AsyncAPI` has the same methods as coroutines:

```python
async with AsyncAPI(token) as api:
    notes = await api.list_notes()
```

- `API` and `AsyncAPI` have one method per API operation, named after its `operationId`
  (`get_note`, `list_team_notes`, `create_webhook`, ...). Each returns the parsed success body
  (an [attrs](https://www.attrs.org/) model from `hackmd_api.models`), `None` for empty
  responses, or `bytes` for NDJSON downloads.
- Optional fields default to `UNSET`, so they are left out of the request. Pass `None` to send
  an explicit `null`, e.g. `models.UpdateNoteBody(description=None)` clears a description.
- Upload images with `File`:
  `api.upload_note_image(note_id, body=models.UploadNoteImageBody(image=File(payload=f, file_name="a.png", mime_type="image/png")))`.

### Errors and retries

- 4xx and 5xx responses raise `HttpResponseError`, or its subclasses `TooManyRequestsError`
  (with `user_limit`, `user_remaining`, `reset_after`) and `InternalServerError`. The original
  response is on `error.response`. Pass `wrap_response_errors=False` to get the generated
  error models back instead.
- GET, HEAD, OPTIONS, PUT and DELETE are retried after network errors, 429 and 5xx, with
  exponential backoff (`retries=3`, `retry_delay=0.1` seconds). Retries stop when
  `x-ratelimit-userremaining` reaches 0. POST and PATCH are never retried.
- `base_url` sets the API endpoint for self-hosted HackMD; `timeout` is in seconds.

### Status codes, headers and ETags

Use the generated module with `api.client` when you need the status or headers. A
conditional request returns `None` on 304:

```python
from hackmd_api.generated.api.user_notes import get_note

response = get_note.sync_detailed(note_id, client=api.client)
etag = response.headers["ETag"]
note = response.parsed

if api.get_note(note_id, if_none_match=etag) is None:
    ...  # not modified, keep the cached note
```

## Development

Run from `python/` with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
uv run python scripts/codegen.py   # regenerate from ../spec/hackmd-openapi.json
uv run ruff check . && uv run ruff format --check .
uv run mypy src tests examples
uv run pytest                      # offline tests, no token needed
```

- `src/hackmd_api/generated/` (raw client) and `src/hackmd_api/_operations.py` (the
  `API`/`AsyncAPI` methods) are generated and committed. Do not edit them by hand.
- Retries and error wrapping live in `src/hackmd_api/_transport.py`, at the HTTP layer, so
  every generated operation gets them.

### Live E2E

```bash
HACKMD_ACCESS_TOKEN=... uv run python tests/e2e/live.py                        # read-only
HACKMD_ACCESS_TOKEN=... HACKMD_E2E_MUTATIONS=1 uv run python tests/e2e/live.py # writes
```

Set `HACKMD_API_ENDPOINT` to target another server, and `HACKMD_E2E_FOLDERS=0` to skip folders.
Use a dedicated account. Deleted notes stay in trash, and uploaded images may remain.
