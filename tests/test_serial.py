import json

import numpy as np
import pytest

from edgeguard.sources.serial import parse_window_line


def test_parse_serial_window():
    line = json.dumps(
        {"timestamp_ms": 42, "sample_rate_hz": 1000, "samples": np.arange(12).tolist()}
    )
    samples, rate, timestamp = parse_window_line(line)
    assert samples.size == 12
    assert rate == 1000
    assert timestamp == 42


@pytest.mark.parametrize(
    "line",
    [
        "not json",
        '{"samples":[1,2,3]}',
        json.dumps({"samples": [1, 2, 3, 4, 5, 6, 7, 8], "sample_rate_hz": 0}),
    ],
)
def test_rejects_invalid_serial_messages(line):
    with pytest.raises(ValueError):
        parse_window_line(line)
