from pathlib import Path

DOCS = Path(__file__).parent.parent / "docs"

def load_chunks():
    chunks = []
    for path in sorted(DOCS.glob("*.md")):
        parts = path.read_text(encoding="utf-8").split("\n## ")
        title = parts[0].splitlines()[0].lstrip("# ")
        for part in parts[1:]:
            section, _, body = part.partition("\n")
            chunks.append({
                "source": path.name,
                "section": section.strip(),
                "text": f"{title} - {section.strip()}\n{body.strip()}",
            })
    return chunks

if __name__ == "__main__":
    chunks = load_chunks()
    print(len(chunks), "chunks")
    print(chunks[0])