#!/usr/bin/env python3
"""R72: YouTube playlist persistence on the accepted R71 signing family."""
from pathlib import Path
import runpy

runpy.run_path("tools/universal-apk-builder/prepare-turbo-r71-33151-env.py", run_name="__main__")
p = Path("uab-project.env")
source = p.read_text()
assert 'UAB_UPDATE_FAMILY_VERSION_CODE="33151"' in source
assert 'export MUSICLAB_VERSION_CODE="33151"' in source
assert 'UAB_UPDATE_FAMILY_APPLICATION_ID="it.verlezza.musiclab.turbo01"' in source
assert 'export METROLIST_APPLICATION_ID="it.verlezza.musiclab.turbo01"' in source
assert "Revisione-71-Spotify-Accesso-Android-Test" in source
updated = source.replace('UAB_UPDATE_FAMILY_VERSION_CODE="33151"', 'UAB_UPDATE_FAMILY_VERSION_CODE="33152"', 1)
updated = updated.replace('export MUSICLAB_VERSION_CODE="33151"', 'export MUSICLAB_VERSION_CODE="33152"', 1)
updated = updated.replace("Revisione-71-Spotify-Accesso-Android-Test", "Revisione-72-YouTube-Playlist", 1)
assert updated.count('UAB_UPDATE_FAMILY_VERSION_CODE="33152"') == 1
assert updated.count('export MUSICLAB_VERSION_CODE="33152"') == 1
p.write_text(updated)
print("[R72] same Turbo family versionCode 33152")
