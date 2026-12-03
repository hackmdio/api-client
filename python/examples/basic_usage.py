"""Create, read, update and delete a note.

HACKMD_ACCESS_TOKEN=... uv run python examples/basic_usage.py
"""

import os

from hackmd_api import API, HttpResponseError, models


def main() -> None:
    with API(os.environ["HACKMD_ACCESS_TOKEN"]) as api:
        me = api.get_me()
        assert me is not None
        print(f"Signed in as {me.name} (@{me.user_path})")

        note = api.create_note(
            body=models.CreateNoteBodyType0(title="Python example", content="# Hello from Python")
        )
        assert isinstance(note, models.SingleNote)
        print(f"Created {note.id}: {note.publish_link}")

        api.update_note(note.id, body=models.UpdateNoteBody(content="# Updated", description=None))
        updated = api.get_note(note.id)
        assert updated is not None
        print(f"Content is now: {updated.content!r}")

        try:
            api.delete_note(note.id)
        except HttpResponseError as error:
            print(f"Delete failed with HTTP {error.code}")
        else:
            print("Deleted")


if __name__ == "__main__":
    main()
