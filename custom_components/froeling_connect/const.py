"""Constants for the Fröling Connect integration."""

from __future__ import annotations

from datetime import timedelta
import logging
from typing import Final

from homeassistant.const import Platform

DOMAIN: Final = "froeling_connect"
LOGGER: Final[logging.Logger] = logging.getLogger(__package__)
PLATFORMS: Final[list[Platform]] = [
    Platform.BINARY_SENSOR,
    Platform.NUMBER,
    Platform.SELECT,
    Platform.SENSOR,
]
ATTRIBUTION: Final = "Data provided by Froeling Connect"
CONF_SEND_CHANGES: Final = "send_changes"

# Polling: the Fröling cloud rate-limits aggressively and values change slowly.
UPDATE_INTERVAL: Final = timedelta(seconds=60)
# Timeout for fetching a single component (one HTTP request).
REQUEST_TIMEOUT: Final = 20
# Delay between component requests to stay below the cloud's rate limit.
REQUEST_DELAY: Final = 0.5
# Number of consecutive failed refreshes tolerated before entities
# are marked unavailable. A single hiccup keeps the last known values.
MAX_CONSECUTIVE_FAILURES: Final = 3
