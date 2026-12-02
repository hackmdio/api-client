"""Offline tests for the behavior in docs/conformance.md. No network access."""

from __future__ import annotations

import asyncio
import io
import json
from collections.abc import Callable
from typing import Any

import httpx2
import pytest

from hackmd_api import (
    API,
    UNSET,
    AsyncAPI,
    File,
    HttpResponseError,
    InternalServerError,
    TooManyRequestsError,
    models,
)
from hackmd_api.generated.api.user_notes import get_note

NOTE: dict[str, Any] = {
    "id": "note-1",
    "title": "Title",
    "content": "Body",
    "description": "",
    "tags": [],
    "createdAt": 1,
    "lastChangedAt": 2,
    "publishType": "view",
    "shortId": "short",
    "publishLink": "https://example.test/s/short",
    "readPermission": "owner",
    "writePermission": "owner",
    "permalink": None,
    "teamPath": None,
    "userPath": "user",
    "publishedAt": None,
    "lastChangeUser": None,
    "tagsUpdatedAt": None,
    "titleUpdatedAt": None,
}
FOLDER: dict[str, Any] = {
    "id": "folder-1",
    "name": "Folder",
    "description": None,
    "icon": None,
    "color": None,
    "parentFolderId": None,
    "createdAt": 1,
    "updatedAt": 2,
}
Reply = httpx2.Response | Exception


class Server:
    """Queue of canned replies; records every request it receives."""

    def __init__(self) -> None:
        self.requests: list[httpx2.Request] = []
        self.replies: list[Reply] = []

    def reply(
        self,
        code: int = 200,
        body: Any = None,
        headers: dict[str, str] | None = None,
        content: bytes | None = None,
    ) -> None:
        if content is not None:
            self.replies.append(httpx2.Response(code, content=content, headers=headers))
        elif body is None:
            self.replies.append(httpx2.Response(code, headers=headers))
        else:
            self.replies.append(httpx2.Response(code, json=body, headers=headers))

    def fail(self, error: Exception) -> None:
        self.replies.append(error)

    def handle(self, request: httpx2.Request) -> httpx2.Response:
        request.read()
        self.requests.append(request)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply

    @property
    def last(self) -> httpx2.Request:
        return self.requests[-1]


@pytest.fixture
def server() -> Server:
    return Server()


@pytest.fixture
def api(server: Server) -> API:
    return API(
        " test-token ",
        "https://example.test/custom/v1/",
        retries=2,
        retry_delay=0,
        transport=httpx2.MockTransport(server.handle),
    )


def body(request: httpx2.Request) -> Any:
    return json.loads(request.content)


# Auth, base URL and paths


def test_auth_base_url_and_path_encoding(api: API, server: Server) -> None:
    server.reply(body=NOTE)
    api.get_note("a/b?#")
    assert server.last.headers["Authorization"] == "Bearer test-token"
    assert server.last.url.raw_path == b"/custom/v1/notes/a%2Fb%3F%23"


def test_query_parameters(api: API, server: Server) -> None:
    server.reply(body=[])
    assert api.get_history(limit=7) == []
    assert server.last.url.query == b"limit=7"
    server.reply(body=[])
    api.get_history()
    assert server.last.url.query == b""


def test_constructor_validation() -> None:
    with pytest.raises(ValueError):
        API(" ")
    for value in (-1, 1.5, True):
        with pytest.raises(ValueError):
            API("token", retries=value)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        API("token", retry_delay=-1)


# Typed responses


def test_typed_models_and_nullable_fields(api: API, server: Server) -> None:
    for owner_id in (None, "owner-id"):
        team = {
            "id": "t",
            "ownerId": owner_id,
            "name": "Docs",
            "logo": "",
            "path": "docs",
            "description": None,
            "visibility": "private",
            "upgraded": False,
            "createdAt": 1,
        }
        server.reply(
            body={
                "id": "u",
                "email": None,
                "name": "User",
                "userPath": "user",
                "photo": "",
                "teams": [team],
                "upgraded": False,
            }
        )
        me = api.get_me()
        assert isinstance(me, models.User)
        assert me.teams[0].owner_id == owner_id


def test_create_note_201_and_207(api: API, server: Server) -> None:
    server.reply(201, NOTE)
    created = api.create_note(body=models.CreateNoteBodyType0(title="Title", content="Body"))
    assert isinstance(created, models.SingleNote)
    assert body(server.last) == {"title": "Title", "content": "Body"}

    server.reply(207, {"note": NOTE, "error": "Folder unavailable"})
    partial = api.create_note(body=models.CreateNoteBodyType0(title="Title"))
    assert isinstance(partial, models.CreateNoteMultiStatusResponse)
    assert partial.note.id == "note-1"


def test_patch_distinguishes_omitted_and_null(api: API, server: Server) -> None:
    cases: list[tuple[dict[str, Any], dict[str, Any]]] = [
        ({}, {}),
        ({"description": "Changed"}, {"description": "Changed"}),
        ({"description": ""}, {"description": ""}),
        ({"description": None}, {"description": None}),
        ({"parent_folder_id": None, "title": "T"}, {"parentFolderId": None, "title": "T"}),
    ]
    for fields, wire in cases:
        server.reply(202)
        api.update_note("note-1", body=models.UpdateNoteBody(**fields))
        assert body(server.last) == wire
    assert models.UpdateNoteBody().description is UNSET


def test_multipart_upload(api: API, server: Server) -> None:
    server.reply(201, {"data": {"link": "https://example.test/image.png"}})
    image = File(
        payload=io.BytesIO(b"\x89PNG\x00\xff"), file_name="test.png", mime_type="image/png"
    )
    result = api.upload_note_image("note-1", body=models.UploadNoteImageBody(image=image))
    assert result is not None
    assert result.data.link == "https://example.test/image.png"
    request = server.last
    assert request.url.path == "/custom/v1/notes/note-1/images"
    assert request.headers["Content-Type"].startswith("multipart/form-data; boundary=")
    assert b'name="image"; filename="test.png"' in request.content
    assert b"Content-Type: image/png" in request.content
    assert b"\x89PNG\x00\xff" in request.content


def test_folders_and_order(api: API, server: Server) -> None:
    server.reply(201, FOLDER)
    folder = api.create_folder(
        body=models.CreateUserFolderBody(name="Folder", parent_folder_id="p")
    )
    assert folder is not None and folder.name == "Folder"
    assert body(server.last) == {"name": "Folder", "parentFolderId": "p"}

    server.reply(body={"root": ["folder-1"]})
    order = api.get_folder_order()
    assert order is not None and order["root"] == ["folder-1"]
    server.reply(204)
    api.update_folder_order(body=models.UpdateFolderOrderBody(order=order))
    assert body(server.last) == {"order": {"root": ["folder-1"]}}


def test_ndjson_export_returns_bytes(api: API, server: Server) -> None:
    server.reply(content=b'{"id":1}\n{"id":2}\n', headers={"Content-Type": "application/x-ndjson"})
    assert api.export_webhook_deliveries("hook-1") == b'{"id":1}\n{"id":2}\n'


# ETag


def test_etag_conditional_get(api: API, server: Server) -> None:
    server.reply(body=NOTE, headers={"ETag": 'W/"one"'})
    response = get_note.sync_detailed("note-1", client=api.client)
    assert response.headers["ETag"] == 'W/"one"'
    assert isinstance(response.parsed, models.SingleNote)
    assert "If-None-Match" not in server.last.headers

    server.reply(304, headers={"ETag": 'W/"one"'})
    assert api.get_note("note-1", if_none_match='W/"one"') is None
    assert server.last.headers["If-None-Match"] == 'W/"one"'

    server.reply(body=NOTE)
    note = api.get_team_note("docs", "note-1", if_none_match="stale")
    assert note is not None and note.content == "Body"
    assert server.last.url.path == "/custom/v1/teams/docs/notes/note-1"


# Retries


def test_idempotent_requests_retry(api: API, server: Server) -> None:
    for _ in range(2):  # retry budget is per call
        server.fail(httpx2.ConnectError("offline"))
        server.reply(503)
        server.reply(body=NOTE)
        note = api.get_note("note-1")
        assert note is not None and note.id == "note-1"
    assert len(server.requests) == 6

    server.reply(429)
    server.reply(body=[])
    assert api.list_notes() == []

    server.reply(503)
    server.reply(204)
    api.delete_note("note-1")
    assert [r.method for r in server.requests[-2:]] == ["DELETE", "DELETE"]


@pytest.mark.parametrize(
    "call",
    [
        lambda api: api.create_note(body=models.CreateNoteBodyType0(title="t")),
        lambda api: api.update_note("n", body=models.UpdateNoteBody(title="t")),
        lambda api: api.upload_note_image(
            "n",
            body=models.UploadNoteImageBody(
                image=File(payload=io.BytesIO(b"x"), file_name="x.png", mime_type="image/png")
            ),
        ),
    ],
)
def test_post_and_patch_never_retry(api: API, server: Server, call: Callable[[API], Any]) -> None:
    server.reply(503)
    with pytest.raises(InternalServerError):
        call(api)
    assert len(server.requests) == 1


def test_retry_exhaustion_and_rate_limit(api: API, server: Server) -> None:
    for _ in range(3):
        server.reply(503)
    with pytest.raises(InternalServerError):
        api.list_notes()
    assert len(server.requests) == 3

    server.reply(
        429,
        headers={
            "x-ratelimit-userlimit": "100",
            "x-ratelimit-userremaining": "0",
            "x-ratelimit-userreset": "1700000000",
        },
    )
    with pytest.raises(TooManyRequestsError) as caught:
        api.list_notes()
    assert len(server.requests) == 4  # no retry once the quota is exhausted
    assert (caught.value.user_limit, caught.value.user_remaining) == (100, 0)
    assert caught.value.reset_after == 1700000000


def test_retries_disabled(server: Server) -> None:
    api = API("token", retries=0, transport=httpx2.MockTransport(server.handle))
    server.reply(503)
    with pytest.raises(InternalServerError):
        api.get_me()
    assert len(server.requests) == 1


# Errors


def test_error_keeps_response_but_message_is_safe(api: API, server: Server) -> None:
    server.reply(404, {"error": "private-note-body"})
    with pytest.raises(HttpResponseError) as caught:
        api.get_note("missing")
    error = caught.value
    assert type(error) is HttpResponseError
    assert error.code == 404
    assert error.response.json() == {"error": "private-note-body"}
    assert "private-note-body" not in str(error)
    assert "test-token" not in str(error)


def test_unwrapped_errors_return_error_models(server: Server) -> None:
    api = API(
        "token",
        retries=0,
        wrap_response_errors=False,
        transport=httpx2.MockTransport(server.handle),
    )
    server.reply(404, {"error": "Note not found"})
    result: Any = api.get_note("missing")
    assert isinstance(result, models.ApiErrorResponse)
    assert result.error == "Note not found"


# Async


def test_async_client_retries_and_raises(server: Server) -> None:
    async def run() -> None:
        async with AsyncAPI(
            "token", retries=1, retry_delay=0, transport=httpx2.MockTransport(server.handle)
        ) as api:
            server.reply(503)
            server.reply(body=NOTE)
            note = await api.get_note("note-1")
            assert note is not None and note.id == "note-1"

            server.reply(503)
            with pytest.raises(InternalServerError):
                await api.create_note(body=models.CreateNoteBodyType0(title="t"))

    asyncio.run(run())
    assert [r.method for r in server.requests] == ["GET", "GET", "POST"]
