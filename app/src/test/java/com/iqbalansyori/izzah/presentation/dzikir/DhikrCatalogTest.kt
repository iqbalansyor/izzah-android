package com.iqbalansyori.izzah.presentation.dzikir

import assertk.assertThat
import assertk.assertions.isGreaterThan
import assertk.assertions.isTrue
import org.junit.jupiter.api.Test

class DhikrCatalogTest {
    @Test
    fun `every library category has readings with a positive repeat`() {
        DhikrCategory.entries.forEach { c ->
            val items = DhikrCatalog.items(c)
            assertThat(items.size).isGreaterThan(0)
            assertThat(items.all { it.repeat >= 1 }).isTrue()
        }
    }

    @Test
    fun `no reading repeats inside one category`() {
        DhikrCategory.entries.forEach { c ->
            val items = DhikrCatalog.items(c)
            assertThat(items.map { it.arabic }.toSet().size == items.size).isTrue()
        }
    }
}
