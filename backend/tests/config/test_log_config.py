"""Tests for the log formatters."""

import logging

from backend.config.log_config import StandardFormatter


def test_line_breaks_in_messages_cannot_forge_log_lines():
    record = logging.LogRecord("api", logging.INFO, "f.py", 1, "exchange: %s", ("x\r\n2026-01-01 ERROR forged",), None)

    line = StandardFormatter("svc").format(record)

    assert "\n" not in line and "\r" not in line
    assert "x\\r\\n2026-01-01 ERROR forged" in line
