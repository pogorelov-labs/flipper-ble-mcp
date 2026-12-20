"""Device matching (no Bluetooth or third-party deps needed)."""

from types import SimpleNamespace

from flipper_ble_mcp import ble_worker as w


def _seen(name=None, local_name=None, uuids=()):
    return SimpleNamespace(name=name), SimpleNamespace(local_name=local_name, service_uuids=list(uuids))


def test_matches_default_name():
    assert w._is_flipper(*_seen(name="Flipper Abcd"))
    assert w._is_flipper(*_seen(local_name="Flipper Abcd"))


def test_matches_renamed_device_by_service_uuid():
    assert w._is_flipper(*_seen(name="Custom", uuids=["00003082-0000-1000-8000-00805F9B34FB"]))


def test_ignores_other_devices():
    assert not w._is_flipper(*_seen())
    assert not w._is_flipper(*_seen(name="Headphones", uuids=["0000180f-0000-1000-8000-00805f9b34fb"]))
