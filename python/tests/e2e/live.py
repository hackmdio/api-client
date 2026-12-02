"""Live E2E against a real HackMD API. Run explicitly; never collected by pytest.

    HACKMD_ACCESS_TOKEN=... uv run python tests/e2e/live.py
    HACKMD_E2E_MUTATIONS=1 ... # also create/update/delete notes and folders

Use a dedicated account. Created notes go to trash; uploaded images may remain.
"""

from __future__ import annotations

import io
import os
import unittest
from collections.abc import Callable
from pathlib import Path
from uuid import uuid4

from hackmd_api import API, File, HttpResponseError, models
from hackmd_api.generated.api.user_notes import get_note

ROOT = Path(__file__).resolve().parents[3]
MUTATIONS = os.environ.get("HACKMD_E2E_MUTATIONS") == "1"
FOLDERS = os.environ.get("HACKMD_E2E_FOLDERS") != "0"


class LiveE2E(unittest.TestCase):
    api: API

    @classmethod
    def setUpClass(cls) -> None:
        token = os.environ.get("HACKMD_ACCESS_TOKEN", "").strip()
        if not token:
            raise RuntimeError("HACKMD_ACCESS_TOKEN is required (see python/README.md)")
        endpoint = os.environ.get("HACKMD_API_ENDPOINT", "").strip() or "https://api.hackmd.io/v1"
        cls.api = API(token, endpoint, retries=2, retry_delay=0.25)
        cls.addClassCleanup(cls.api.close)
        print(f"Live E2E: {endpoint}; mutations={MUTATIONS}; folders={FOLDERS}", flush=True)

    def track(self, resource_id: str, delete: Callable[[str], None]) -> None:
        """Delete exactly this resource after the test; a 404 means already gone."""

        def cleanup() -> None:
            try:
                delete(resource_id)
            except HttpResponseError as error:
                if error.code != 404:
                    raise

        self.addCleanup(cleanup)

    def test_reads(self) -> None:
        me = self.api.get_me()
        assert me is not None
        self.assertIsInstance(me.user_path, str)
        self.assertIsInstance(self.api.list_notes(), list)
        self.assertIsInstance(self.api.list_teams(), list)
        self.assertIsInstance(self.api.get_history(limit=7), list)
        if FOLDERS:
            self.assertIsInstance(self.api.list_folders(), list)

    @unittest.skipUnless(MUTATIONS, "Set HACKMD_E2E_MUTATIONS=1 to enable writes")
    def test_note_lifecycle_etag_and_image(self) -> None:
        title = f"e2e-python-note-{uuid4().hex}"
        created = self.api.create_note(
            body=models.CreateNoteBodyType0(title=title, content="# initial\n", tags=["e2e"])
        )
        assert isinstance(created, models.SingleNote), "note created but folder placement failed"
        self.track(created.id, self.api.delete_note)

        first = get_note.sync_detailed(created.id, client=self.api.client)
        etag = first.headers["ETag"]
        self.assertIsNone(self.api.get_note(created.id, if_none_match=etag))

        self.api.update_note(
            created.id,
            body=models.UpdateNoteBody(
                title=f"{title}-patched",
                content="# patched\n",
                description=None,
            ),
        )
        changed = self.api.get_note(created.id, if_none_match=etag)
        assert changed is not None
        self.assertEqual(changed.title, f"{title}-patched")

        image = (ROOT / "nodejs/tests/fixtures/hackmd-cute-logo.png").read_bytes()
        uploaded = self.api.upload_note_image(
            created.id,
            body=models.UploadNoteImageBody(
                image=File(
                    payload=io.BytesIO(image), file_name=f"{title}.png", mime_type="image/png"
                )
            ),
        )
        assert uploaded is not None
        self.assertTrue(uploaded.data.link)

    @unittest.skipUnless(MUTATIONS and FOLDERS, "Folder writes disabled")
    def test_folder_lifecycle(self) -> None:
        name = f"e2e-python-folder-{uuid4().hex}"
        folder = self.api.create_folder(body=models.CreateUserFolderBody(name=name))
        assert folder is not None
        self.track(folder.id, self.api.delete_folder)
        self.api.update_folder(folder.id, body=models.UpdateUserFolderBody(description="e2e"))
        fetched = self.api.get_folder(folder.id)
        assert fetched is not None
        self.assertEqual(fetched.description, "e2e")


if __name__ == "__main__":
    unittest.main(verbosity=2)
