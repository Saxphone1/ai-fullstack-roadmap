from pathlib import Path

import pytest

from backup_file import backup_file


def test_backup_file_copies_content_and_preserves_source(tmp_path: Path) -> None:
    source = tmp_path / "notes.txt"
    source.write_text("hello, Python", encoding="utf-8")

    backup = backup_file(source)

    assert backup == tmp_path / "notes_备份.txt"
    assert backup.read_text(encoding="utf-8") == "hello, Python"
    assert source.read_text(encoding="utf-8") == "hello, Python"


def test_backup_file_supports_file_without_suffix(tmp_path: Path) -> None:
    source = tmp_path / "README"
    source.write_text("content", encoding="utf-8")

    backup = backup_file(source)

    assert backup.name == "README_备份"
    assert backup.read_text(encoding="utf-8") == "content"


def test_backup_file_raises_for_missing_source(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        backup_file(tmp_path / "missing.txt")


def test_backup_file_raises_for_directory(tmp_path: Path) -> None:
    with pytest.raises(IsADirectoryError):
        backup_file(tmp_path)
