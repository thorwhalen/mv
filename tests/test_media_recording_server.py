"""Where the media recording example saves what it is sent."""

import importlib
from pathlib import Path

import pytest

import mv

pytest.importorskip("fastapi")
pytest.importorskip("jinja2")
pytest.importorskip("multipart")
testclient = pytest.importorskip("fastapi.testclient")  # needs httpx

EXAMPLE = Path(mv.__file__).parent / "examples" / "media_recording"


@pytest.fixture
def recordings(tmp_path):
    return tmp_path / "recordings"


@pytest.fixture
def upload(recordings, monkeypatch):
    monkeypatch.chdir(EXAMPLE)  # it looks for its pages in the current directory
    monkeypatch.setenv("MV_MEDIA_RECORDINGS_DIR", str(recordings))
    monkeypatch.syspath_prepend(str(EXAMPLE))
    server = importlib.reload(importlib.import_module("media_recording_server"))
    client = testclient.TestClient(server.app)

    def upload(space="/test", **form):
        return client.post(
            f"/upload_chunk{space}", files={"file": ("x.webm", b"video")}, data=form
        )

    upload.get = client.get
    return upload


def _saved(recordings):
    files = (path for path in recordings.parent.rglob("*") if path.is_file())
    return [path.relative_to(recordings).as_posix() for path in files]


def test_what_the_pages_send_is_saved(upload, recordings):
    answer = upload(
        session="250131_120000",
        start_ts="2025-01-31T12:00:00.000Z",
        end_ts="2025-01-31T12:00:05.000Z",
    )
    assert answer.status_code == 200
    assert upload.get("/video/test").status_code == 200
    assert upload.get("/audio/test").status_code == 200
    name = "20250131T120000000Z_20250131T120005000Z.webm"
    assert _saved(recordings) == [f"test/250131_120000/{name}"]


@pytest.mark.parametrize(
    "space, session", [("/my space.v2", "take 1"), ("/été", "a+b"), ("", None)]
)
def test_any_plain_name_will_do(upload, recordings, space, session):
    assert upload(space, session=session).status_code == 200
    (path,) = _saved(recordings)
    assert path.startswith(space[1:] or "catch_all_space")


@pytest.mark.parametrize(
    "form",
    [{"session": name} for name in ("a/b", "a\\b", "/a", "..", ".", " ", "C:a", "a\nb")]
    # (dots and colons are taken out of a timestamp)
    + [{"session": "take", "start_ts": name} for name in ("a/b", "a\\b", "/a", "..")]
    + [{"session": "take", "start_ts": "1", "end_ts": name} for name in ("/a", "\\a")],
    ids=str,
)
def test_other_names_are_refused(upload, recordings, form):
    assert upload(**form).status_code == 400
    assert _saved(recordings) == []


@pytest.mark.parametrize("space", ["/a%5Cb", "/%20", "/C%3Aa"])
def test_other_spaces_are_refused(upload, recordings, space):
    assert upload.get(f"/video{space}").status_code == 400
    assert upload.get(f"/audio{space}").status_code == 400
    assert upload(space).status_code == 400
    assert _saved(recordings) == []
