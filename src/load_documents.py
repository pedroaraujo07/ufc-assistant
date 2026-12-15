from pathlib import Path

processed = Path("data/processed")

for archive in processed.rglob("*.md"):

    archive_text = archive.read_text(encoding="utf-8")

    print(f"Documento: {archive.name}")
    print(f"Caminho: {archive.resolve()}")
    print(f"Caracteres: {len(archive_text)}\n")