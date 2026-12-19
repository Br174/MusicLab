import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const root = new URL('../../../', import.meta.url);
const read = p => readFileSync(new URL(p, root), 'utf8');
const menu = 'app/src/main/kotlin/com/metrolist/music/ui/menu/';
const sync = read('app/src/main/kotlin/com/metrolist/music/utils/SyncUtils.kt');
const normal = read(menu + 'AddToPlaylistDialog.kt');
const online = read(menu + 'AddToPlaylistDialogOnline.kt');
const youtube = read('innertube/src/main/kotlin/com/metrolist/innertube/YouTube.kt');
test('normal dialog routes all additions through shared persistence', () => {
  assert.match(normal, /syncUtils\.saveSongsToPlaylist\(/);
  assert.doesNotMatch(normal, /database\.addSongsToPlaylist\(/);
});
test('online dialog routes every addition through shared persistence', () => {
  assert.equal((online.match(/syncUtils\.saveSongsToPlaylist\(/g) || []).length, 3);
  assert.doesNotMatch(online, /database\.addSongsToPlaylist\(/);
});
test('remote writes require baseline and confirmed new remote occurrence before local insert', () => {
  const block = sync.slice(sync.indexOf('suspend fun saveSongsToPlaylist('), sync.indexOf('suspend fun syncPlaylistSuspend'));
  assert.match(block, /val baseline =/);
  assert.match(block, /YouTube\.addToPlaylist\(/);
  assert.match(block, /confirmedPlaylistAdditions\(/);
  assert.match(block, /database\.addSongsToPlaylist\(targetPlaylist, confirmed/);
  assert.ok(block.indexOf('confirmedPlaylistAdditions(') < block.indexOf('database.addSongsToPlaylist(targetPlaylist, confirmed'));
});
test('playlist reads prioritize actual playlist shelf and share continuation selection', () => {
  const block = youtube.slice(youtube.indexOf('suspend fun playlist(playlistId:'), youtube.indexOf('suspend fun playlistContinuation('));
  assert.match(block, /playlistId\.removePrefix\("VL"\)/);
  assert.match(block, /val playlistShelf =/);
  assert.match(block, /songs = shelfContents/);
  assert.match(block, /songsContinuation = shelfContents/);
});
test('known YouTube selection retains the original video instead of re-searching title', () => {
  const selection = read(menu + 'YouTubeSelectionSongMenu.kt');
  assert.match(selection, /useExactYouTubeIds = true/);
  assert.match(online, /if \(useExactYouTubeIds\)/);
  assert.match(online, /resolvedSongIds\[index\] = song.id/);
});
test('playlist rows are not discarded only because setVideoId is absent', () => {
  const page = read('innertube/src/main/kotlin/com/metrolist/innertube/pages/PlaylistPage.kt');
  assert.doesNotMatch(page, /setVideoId = renderer\.playlistSetVideoId\s*\?:\s*return null/);
});
test('opening an empty synced playlist hydrates its locally missing songs', () => {
  const viewmodel = read('app/src/main/kotlin/com/metrolist/music/viewmodels/LocalPlaylistViewModel.kt');
  assert.match(viewmodel, /localPlaylist\?\.songCount == 0/);
  assert.match(viewmodel, /syncUtils\.syncPlaylistSuspend\(browseId, playlistId\)/);
});
