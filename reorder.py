#!/usr/bin/env python3
# Copyright (c) Jupyter Development Team.
# Distributed under the terms of the Modified BSD License.
from pathlib import Path

manifests_path = Path("manifests")

for file in manifests_path.rglob("*.md"):
    file_content = file.read_text()
    TIMESTAMP_LINE = "Build timestamp: "
    pos = file_content.find(TIMESTAMP_LINE)
    month = file_content[pos + len(TIMESTAMP_LINE) : pos + len(TIMESTAMP_LINE) + 7]
    (manifests_path / month).mkdir(exist_ok=True)
    file.rename(manifests_path / month / file.name)
