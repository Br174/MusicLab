package com.metrolist.music.utils

import org.junit.Assert.assertEquals
import org.junit.Test

class PlaylistSyncTest {
    @Test
    fun `incomplete liked songs preserve unmatched local likes`() {
        assertEquals(false, hasCompleteLikedSongsResponse(fetchedCount = 296, advertisedCount = 321))
        assertEquals(true, hasCompleteLikedSongsResponse(fetchedCount = 296, advertisedCount = null))
    }

    @Test
    fun `local-only songs are preserved`() {
        assertEquals(
            listOf(2),
            localSongIndexesAbsentFromRemote(listOf("a", "b", "c"), listOf("a", "b")),
        )
    }

    @Test
    fun `duplicate occurrences are compared separately`() {
        assertEquals(
            listOf(1),
            localSongIndexesAbsentFromRemote(listOf("a", "a"), listOf("a")),
        )
    }

    @Test
    fun `remote ordering does not create local-only songs`() {
        assertEquals(
            emptyList<Int>(),
            localSongIndexesAbsentFromRemote(listOf("a", "b"), listOf("b", "a")),
        )
    }

    @Test
    fun `existing occurrence is not mistaken for a newly saved duplicate`() {
        assertEquals(emptyList<Pair<String, String?>>(), confirmedPlaylistAdditions(
            listOf("a"), listOf("a" to "old"), listOf("a" to "old"),
        ))
    }

    @Test
    fun `only new remote duplicate occurrence is confirmed`() {
        assertEquals(listOf("a" to "new"), confirmedPlaylistAdditions(
            listOf("a", "a"), listOf("a" to "old"), listOf("a" to "old", "a" to "new"),
        ))
    }

    @Test
    fun `partial save cannot report success for missing video`() {
        assertEquals(listOf("b" to "new"), confirmedPlaylistAdditions(
            listOf("a", "b"), emptyList(), listOf("b" to "new"),
        ))
    }

    @Test
    fun `missing old key never assigns ambiguous remote ID`() {
        assertEquals(listOf("a" to null), confirmedPlaylistAdditions(
            listOf("a"), listOf("a" to null), listOf("a" to "one", "a" to "two"),
        ))
    }
}
