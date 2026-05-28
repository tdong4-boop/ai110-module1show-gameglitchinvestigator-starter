from io import BytesIO

import pytest

from portfolio_utils import (
    display_name_from_path,
    list_uploaded_files,
    media_kind,
    normalize_category,
    sanitize_filename,
    save_uploaded_file,
)


class FakeUpload:
    def __init__(self, name: str, data: bytes):
        self.name = name
        self._data = data

    def getbuffer(self):
        return BytesIO(self._data).getbuffer()


def test_sanitize_filename_removes_paths_and_normalizes_text():
    assert sanitize_filename("../My Demo Track.MP3") == "my-demo-track.mp3"
    assert sanitize_filename("   !!!.PNG") == "upload.png"


def test_normalize_category_rejects_unknown_values():
    assert normalize_category("Music") == "music"

    with pytest.raises(ValueError):
        normalize_category("private")


def test_save_and_list_uploaded_files(tmp_path):
    image_upload = FakeUpload("Sketch 01.PNG", b"fake image")
    audio_upload = FakeUpload("Beat.wav", b"fake audio")

    image_path = save_uploaded_file(image_upload, "art", base_dir=tmp_path)
    audio_path = save_uploaded_file(audio_upload, "music", base_dir=tmp_path)

    assert image_path.read_bytes() == b"fake image"
    assert audio_path.read_bytes() == b"fake audio"
    assert list_uploaded_files(base_dir=tmp_path) == [image_path, audio_path]
    assert list_uploaded_files(category="music", base_dir=tmp_path) == [audio_path]


def test_media_kind_and_display_name():
    assert media_kind("portrait.jpg") == "image"
    assert media_kind("demo.mp3") == "audio"
    assert media_kind("clip.mp4") == "video"
    assert media_kind("notes.pdf") == "file"
    assert display_name_from_path("black-cherry_room.wav") == "Black Cherry Room"
