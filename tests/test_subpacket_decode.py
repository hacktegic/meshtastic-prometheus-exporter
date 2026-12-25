"""Tests for decoding library-injected convenience fields from raw payloads.

`user`, `telemetry` and `neighborinfo` are not `Data` protobuf fields: the
meshtastic library injects them only when it decodes the payload itself. A
packet may arrive with just the raw base64 `payload`, in which case the exporter
should decode it rather than raise a `KeyError` (or silently drop a valid
packet).
"""

import base64

from pytest_mock import MockerFixture

import meshtastic_prometheus_exporter.__main__ as exporter
from meshtastic.protobuf import mesh_pb2, telemetry_pb2
from meshtastic_prometheus_exporter.util import (
    decode_subpacket,
    get_decoded_node_metadata_from_cache,
    save_node_metadata_in_cache,
)


def mocked_get_decoded_node_metadata_from_cache(cache, node, metadata):
    return "mocked"


def _b64(msg):
    return base64.b64encode(msg.SerializeToString()).decode()


def test_decode_subpacket_returns_injected_field_when_present():
    decoded = {"user": {"id": "!1", "longName": "n", "shortName": "s"}}
    assert decode_subpacket(decoded, "user", mesh_pb2.User) == decoded["user"]


def test_decode_subpacket_decodes_payload_when_field_absent():
    user = mesh_pb2.User(id="!f9af2000", long_name="Strauss1975", short_name="COC")
    decoded = {"portnum": "NODEINFO_APP", "payload": _b64(user)}

    result = decode_subpacket(decoded, "user", mesh_pb2.User)

    assert result["id"] == "!f9af2000"
    assert result["longName"] == "Strauss1975"
    assert result["shortName"] == "COC"


def test_decode_subpacket_returns_none_without_field_or_payload():
    assert decode_subpacket({"portnum": "NODEINFO_APP"}, "user", mesh_pb2.User) is None


def test_decode_subpacket_returns_none_on_undecodable_payload():
    decoded = {"portnum": "NODEINFO_APP", "payload": "!!! not base64 !!!"}
    assert decode_subpacket(decoded, "user", mesh_pb2.User) is None


def test_nodeinfo_with_raw_payload_is_processed(mocker: MockerFixture):
    """The exact reported failure: NODEINFO_APP with only a raw payload."""
    packet = {
        "from": 4189003776,
        "to": 4294967295,
        "decoded": {
            "portnum": "NODEINFO_APP",
            "payload": "CgkhZjlhZjIwMDASC1N0cmF1c3MxOTc1GgNDT0MiBvAk+a8gACgDQiCEU8XVGR3okiK3XTWNSytnKIFJVBLu/mbLd9NBZXUMag==",
        },
        "id": 3336838256,
        "rxTime": 1798208062,
        "priority": "BACKGROUND",
        "hopStart": 3,
        "relayNode": 255,
    }

    mock_set = mocker.patch.object(
        exporter.meshtastic_node_info_last_heard_timestamp_seconds, "set"
    )
    mocker.patch.object(exporter.meshtastic_mesh_packets_total, "add")

    exporter.on_meshtastic_mesh_packet(packet)

    mock_set.assert_called_once()
    # The decoded User is saved to the cache so later packets are no longer skipped.
    assert get_decoded_node_metadata_from_cache(
        exporter.cache, 4189003776, "long_name"
    ) == ("Strauss1975")


def test_packet_without_decoded_is_ignored(mocker: MockerFixture):
    """A packet with neither a decoded nor encrypted payload must not raise."""
    mock_add = mocker.patch.object(exporter.meshtastic_mesh_packets_total, "add")

    packet = {
        "from": 1819554488,
        "to": 4294967295,
        "id": 3896942666,
        "rxTime": 1770884246,
        "rxSnr": -19.75,
        "rxRssi": -128,
        "hopStart": 3,
        "relayNode": 184,
    }
    exporter.on_meshtastic_mesh_packet(packet)

    mock_add.assert_not_called()


def test_packet_with_decoded_but_no_portnum_is_ignored(mocker: MockerFixture):
    mock_add = mocker.patch.object(exporter.meshtastic_mesh_packets_total, "add")

    packet = {"from": 7, "to": 0, "id": 2, "decoded": {"source": 7}}
    exporter.on_meshtastic_mesh_packet(packet)

    mock_add.assert_not_called()


def test_nodeinfo_without_user_or_payload_is_ignored(mocker: MockerFixture):
    mock_set = mocker.patch.object(
        exporter.meshtastic_node_info_last_heard_timestamp_seconds, "set"
    )
    mocker.patch.object(exporter.meshtastic_mesh_packets_total, "add")

    packet = {
        "from": 1,
        "to": 0,
        "id": 42,
        "decoded": {"portnum": "NODEINFO_APP"},
    }
    exporter.on_meshtastic_mesh_packet(packet)

    mock_set.assert_not_called()


def test_telemetry_with_raw_payload_is_processed(mocker: MockerFixture):
    telemetry = telemetry_pb2.Telemetry()
    telemetry.device_metrics.battery_level = 88
    packet = {
        "from": 111,
        "to": 0,
        "id": 9001,
        "decoded": {"portnum": "TELEMETRY_APP", "payload": _b64(telemetry)},
    }

    # Make the source "known" so the packet is not skipped before telemetry.
    save_node_metadata_in_cache(
        exporter.cache, 111, {"longName": "L", "shortName": "S", "hwModel": "HW"}
    )
    mock_set = mocker.patch.object(
        exporter.meshtastic_telemetry_device_battery_level_percent, "set"
    )
    mocker.patch.object(exporter.meshtastic_mesh_packets_total, "add")

    exporter.on_meshtastic_mesh_packet(packet)

    mock_set.assert_called_once()
    assert mock_set.call_args.args[0] == 88


def test_neighborinfo_with_raw_payload_is_processed(mocker: MockerFixture):
    neighbor_info = mesh_pb2.NeighborInfo(node_id=111)
    neighbor = neighbor_info.neighbors.add()
    neighbor.node_id = 222
    neighbor.snr = 5.5
    packet = {
        "from": 111,
        "to": 0,
        "id": 9002,
        "decoded": {"portnum": "NEIGHBORINFO_APP", "payload": _b64(neighbor_info)},
    }

    save_node_metadata_in_cache(
        exporter.cache, 111, {"longName": "L", "shortName": "S", "hwModel": "HW"}
    )
    mock_set = mocker.patch.object(
        exporter.meshtastic_neighbor_info_snr_decibels, "set"
    )
    mocker.patch.object(exporter.meshtastic_mesh_packets_total, "add")

    exporter.on_meshtastic_mesh_packet(packet)

    mock_set.assert_called_once()
    assert mock_set.call_args.args[0] == 5.5
