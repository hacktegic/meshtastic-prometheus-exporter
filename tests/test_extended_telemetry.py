"""Tests for the extended telemetry metrics.

The guiding requirement is backwards compatibility: a message may arrive
without any of the extended fields (older firmware, other protobuf versions,
partial telemetry). In every such case no extended metric is set and no
exception is raised.
"""

import json

import pytest
from pytest_mock import MockerFixture

import meshtastic_prometheus_exporter.__main__ as exporter
import meshtastic_prometheus_exporter.metrics as metrics


def mocked_get_decoded_node_metadata_from_cache(cache, node, metadata):
    return "mocked"


@pytest.fixture(autouse=True)
def bypass_node_cache(mocker: MockerFixture):
    mocker.patch(
        "meshtastic_prometheus_exporter.__main__.get_decoded_node_metadata_from_cache",
        new=mocked_get_decoded_node_metadata_from_cache,
    )


def _packet(telemetry_body, packet_id=1, source=123456789):
    return json.loads(
        json.dumps(
            {
                "from": source,
                "to": 987654321,
                "decoded": {"portnum": "TELEMETRY_APP", "telemetry": telemetry_body},
                "id": packet_id,
            }
        )
    )


def test_extended_environment_metrics(mocker: MockerFixture):
    mock_adc = mocker.patch.object(
        metrics.meshtastic_telemetry_env_adc_voltage_volts, "set"
    )
    mock_onewire = mocker.patch.object(
        metrics.meshtastic_telemetry_env_one_wire_temperature_celsius, "set"
    )
    mock_wind = mocker.patch.object(
        metrics.meshtastic_telemetry_env_wind_speed_mps, "set"
    )

    packet = _packet(
        {
            "environmentMetrics": {
                "adcVoltageCh0": 1.5,
                "oneWireTemperatureCh3": 22.0,
                "windSpeed": 3.2,
            }
        }
    )
    exporter.on_meshtastic_mesh_packet(packet)

    mock_adc.assert_called_once_with(
        1.5,
        attributes={
            "source": packet["from"],
            "source_long_name": "mocked",
            "source_short_name": "mocked",
            "channel": 0,
        },
    )
    mock_onewire.assert_called_once_with(
        22.0,
        attributes={
            "source": packet["from"],
            "source_long_name": "mocked",
            "source_short_name": "mocked",
            "channel": 3,
        },
    )
    mock_wind.assert_called_once_with(
        3.2,
        attributes={
            "source": packet["from"],
            "source_long_name": "mocked",
            "source_short_name": "mocked",
        },
    )


def test_extended_local_stats(mocker: MockerFixture):
    mock_set = mocker.patch.object(
        metrics.meshtastic_telemetry_local_stats_nodes_online, "set"
    )

    packet = _packet({"localStats": {"numOnlineNodes": 5}})
    exporter.on_meshtastic_mesh_packet(packet)

    mock_set.assert_called_once_with(
        5,
        attributes={
            "source": packet["from"],
            "source_long_name": "mocked",
            "source_short_name": "mocked",
        },
    )


def test_extended_traffic_management_stats(mocker: MockerFixture):
    mock_set = mocker.patch.object(
        metrics.meshtastic_telemetry_traffic_management_packets_inspected_total, "set"
    )

    packet = _packet({"trafficManagementStats": {"packetsInspected": 9}})
    exporter.on_meshtastic_mesh_packet(packet)

    mock_set.assert_called_once_with(
        9,
        attributes={
            "source": packet["from"],
            "source_long_name": "mocked",
            "source_short_name": "mocked",
        },
    )


def test_extended_host_metrics(mocker: MockerFixture):
    mock_set = mocker.patch.object(
        metrics.meshtastic_telemetry_host_freemem_bytes, "set"
    )

    packet = _packet({"hostMetrics": {"freememBytes": 123456}})
    exporter.on_meshtastic_mesh_packet(packet)

    mock_set.assert_called_once_with(
        123456,
        attributes={
            "source": packet["from"],
            "source_long_name": "mocked",
            "source_short_name": "mocked",
        },
    )


def test_extended_power_metrics_channels_4_to_8(mocker: MockerFixture):
    mock_ch4_v = mocker.patch.object(
        metrics.meshtastic_telemetry_power_ch4_voltage_volts, "set"
    )
    mock_ch4_c = mocker.patch.object(
        metrics.meshtastic_telemetry_power_ch4_current_amperes, "set"
    )

    packet = _packet({"powerMetrics": {"ch4Voltage": 12.0, "ch4Current": 500}})
    exporter.on_meshtastic_mesh_packet(packet)

    attrs = {
        "source": packet["from"],
        "source_long_name": "mocked",
        "source_short_name": "mocked",
    }
    mock_ch4_v.assert_called_once_with(12.0, attributes=attrs)
    mock_ch4_c.assert_called_once_with(0.5, attributes=attrs)


def test_extended_old_packet_still_works(mocker: MockerFixture):
    """A packet without any extended fields must not raise."""
    mock_temp = mocker.patch.object(
        metrics.meshtastic_telemetry_env_temperature_celsius, "set"
    )
    mock_adc = mocker.patch.object(
        metrics.meshtastic_telemetry_env_adc_voltage_volts, "set"
    )

    packet = _packet({"environmentMetrics": {"temperature": 21.0}})
    exporter.on_meshtastic_mesh_packet(packet)

    mock_temp.assert_called_once()
    mock_adc.assert_not_called()


def test_extended_power_metrics_absent_channels(mocker: MockerFixture):
    """Only wire the channels that are actually present."""
    mock_ch4 = mocker.patch.object(
        metrics.meshtastic_telemetry_power_ch4_voltage_volts, "set"
    )
    mock_ch8 = mocker.patch.object(
        metrics.meshtastic_telemetry_power_ch8_voltage_volts, "set"
    )

    packet = _packet({"powerMetrics": {"ch8Voltage": 3.3}})
    exporter.on_meshtastic_mesh_packet(packet)

    mock_ch4.assert_not_called()
    mock_ch8.assert_called_once()
