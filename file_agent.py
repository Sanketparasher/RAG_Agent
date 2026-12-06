from pathlib import Path

LOG_FOLDER = Path("sample_logs")

def list_files() -> str:
    """List all files inside the sample_logs folder."""
    names = []
    for item in LOG_FOLDER.iterdir():
        if item.is_file():
            names.append(item.name)
    return "\n".join(names)

def read_file(filename: str) -> str:
    """Read the text inside a file in sample_logs."""
    target = LOG_FOLDER / Path(filename).name
    if not target.is_file():
        return f"File '{filename}' not found in sample_logs."
    return target.read_text(encoding="utf-8")

print(read_file(".env"))