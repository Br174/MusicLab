#!/usr/bin/env python3
"""Fail closed on any R72 source outside the approved YouTube playlist scope."""
import subprocess

BASE = "f97e3e85435712e79c9b232ab48c226684a39c3d"
EXPECTED = set([
    ".codex/hooks.json",
    ".codex/hooks/motorlab_boot.py",
    ".github/workflows/musiclab-r72-youtube-playlist-33152-apk.yml",
    ".motorlab/MOTORLAB_BOOT_CAPSULE.txt",
    ".motorlab/MOTORLAB_LOCAL_CORE.txt",
    ".motorlab/MOTORLAB_LOCAL_CORE_LAST_GOOD.txt",
    ".motorlab/MOTORLAB_SYNC_STATE.txt",
    ".motorlab/scudo360-contracts.json",
    ".motorlab/scudo360-r40-plan.json",
    "app/src/main/kotlin/com/metrolist/music/ui/menu/AddToPlaylistDialog.kt",
    "app/src/main/kotlin/com/metrolist/music/ui/menu/AddToPlaylistDialogOnline.kt",
    "app/src/main/kotlin/com/metrolist/music/ui/menu/YouTubeSelectionSongMenu.kt",
    "app/src/main/kotlin/com/metrolist/music/utils/SyncUtils.kt",
    "app/src/main/kotlin/com/metrolist/music/viewmodels/LocalPlaylistViewModel.kt",
    "app/src/main/res/values-it/musiclab_strings.xml",
    "app/src/main/res/values/musiclab_strings.xml",
    "app/src/test/kotlin/com/metrolist/music/utils/PlaylistSyncTest.kt",
    "cloudflare/music-intelligence/test/musiclab-r72-youtube-playlist-persistence.test.mjs",
    "innertube/src/main/kotlin/com/metrolist/innertube/YouTube.kt",
    "innertube/src/main/kotlin/com/metrolist/innertube/pages/PlaylistPage.kt",
    "tools/universal-apk-builder/prepare-turbo-r72-33152-env.py",
    "tools/universal-apk-builder/verify-r72-youtube-playlist-scope.py"
])
def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()

subprocess.run(["git", "merge-base", "--is-ancestor", BASE, "HEAD"], check=True)
actual = set(filter(None, git("diff", "--name-only", BASE, "HEAD").splitlines()))
assert actual == EXPECTED, "Unexpected R72 changes: " + repr(sorted(actual ^ EXPECTED))
for protected in (
    "app/src/main/kotlin/com/metrolist/music/ui/screens/SpotifyLoginScreen.kt",
    "app/src/main/kotlin/com/metrolist/spotify/SpotifyAuth.kt",
    "app/src/main/kotlin/com/metrolist/spotify/Spotify.kt",
    "app/src/main/kotlin/com/metrolist/music/utils/SpotifyTokenManager.kt",
    "app/src/main/kotlin/com/metrolist/music/playback/MusicService.kt",
    "app/build.gradle.kts",
    "app/src/main/AndroidManifest.xml",
):
    assert git("rev-parse", BASE + ":" + protected) == git("rev-parse", "HEAD:" + protected), protected
subprocess.run(["git", "diff", "--check", BASE, "HEAD"], check=True)
print("[R72] Exact R71 lineage and protected Spotify/player/package sources verified")
