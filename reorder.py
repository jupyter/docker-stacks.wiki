from pathlib import Path

manifests_path = Path("manifests")
months = set()

for file in manifests_path.glob("*.md"):
    file_content = file.read_text()
    pos = file_content.find("Build datetime: ")
    month = file_content[pos + 16: pos + 26]
    if month not in months:
        (manifests_path / month).mkdir()
        months.add(month)
    file.rename(manifests_path / month / file.name)
