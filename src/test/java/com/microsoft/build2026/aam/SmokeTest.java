package com.microsoft.build2026.aam;

import org.junit.jupiter.api.Test;

import static org.assertj.core.api.Assertions.assertThat;

/**
 * Lightweight sanity test — does not load the Spring context so it runs
 * without a database or network. Integration tests live under src/test with
 * their own profiles.
 */
class SmokeTest {
    @Test
    void jvmIsSane() {
        assertThat(Runtime.version().feature()).isGreaterThanOrEqualTo(21);
    }
}
