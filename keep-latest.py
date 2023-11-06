from pathlib import Path

MAX_NUMBER_OF_MANIFESTS = 4500

manifest_files = []

for file in Path("manifests").glob("*.md"):
    file_content = file.read_text()
    pos = file_content.find("Build datetime: ")
    timestamp = file_content[pos + 16: pos + 36]
    manifest_files.append((timestamp, file))

manifest_files.sort(reverse=True)
for _, file in manifest_files[MAX_NUMBER_OF_MANIFESTS:]:
    file.unlink()
