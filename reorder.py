#!/usr/bin/env python3
# Copyright (c) Jupyter Development Team.
# Distributed under the terms of the Modified BSD License.
from pathlib import Path

THIS_DIR = Path(__file__).parent.resolve()
MANIFESTS_PATH = THIS_DIR / "manifests"


def get_manifest_timestamp(manifest_file: Path) -> str:
    file_content = manifest_file.read_text()
    TIMESTAMP_PREFIX = "Build timestamp: "
    TIMESTAMP_LENGTH = 20
    timestamp = file_content[
        file_content.find(TIMESTAMP_PREFIX) + len(TIMESTAMP_PREFIX) :
    ][:TIMESTAMP_LENGTH]
    # Should be good enough till year 2100
    assert timestamp.startswith("20"), timestamp
    assert timestamp.endswith("Z"), timestamp
    return timestamp


for file in MANIFESTS_PATH.rglob("*.md"):
    timestamp = get_manifest_timestamp(file)
    year_month = timestamp[:7]
    year = year_month[:4]
    file_proper_dir = MANIFESTS_PATH / year / year_month
    file_proper_dir.mkdir(exist_ok=True)
    file.rename(file_proper_dir / file.name)
