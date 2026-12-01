"""Small file-backup exercise used for Week 01 Python practice."""

from pathlib import Path
import shutil


def backup_file(source: str | Path) -> Path:
    """Copy a file next to itself with '_备份' inserted before its suffix."""
    source_path = Path(source)

    if not source_path.exists():
        raise FileNotFoundError(source_path)
    if not source_path.is_file():
        raise IsADirectoryError(source_path)

    backup_name = f"{source_path.stem}_备份{source_path.suffix}"
    backup_path = source_path.with_name(backup_name)
    if backup_path.resolve() == source_path.resolve():
        raise ValueError("Source and backup paths must be different")

    shutil.copy2(source_path, backup_path)
    return backup_path


if __name__ == "__main__":
    input_path = input("请输入需要备份的文件路径：").strip()
    try:
        result = backup_file(input_path)
    except (OSError, ValueError) as exc:
        print(f"备份失败：{exc}")
    else:
        print(f"备份完成：{result}")
