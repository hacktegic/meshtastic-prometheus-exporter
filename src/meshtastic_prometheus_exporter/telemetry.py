import logging
import json
from meshtastic.protobuf import telemetry_pb2
from meshtastic_prometheus_exporter.metrics import *
from meshtastic_prometheus_exporter.util import (
    decode_subpacket,
    get_decoded_node_metadata_from_cache,
)

logger = logging.getLogger("meshtastic_prometheus_exporter")


def _set_guarded(metrics_dict, key, gauge, attributes, scale=1):
    """Set ``gauge`` from ``metrics_dict[key]`` only when the field is present.

    This is the compatibility boundary: a message may arrive without the field
    (older firmware, other protobuf versions, partial telemetry), in which case
    the metric is simply not set and no error is raised.
    """
    if key in metrics_dict:
        value = metrics_dict[key]
        gauge.set(value * scale if scale != 1 else value, attributes=attributes)


def on_extended_environment_metrics_telemetry(packet, telemetry_attributes):
    """Read EnvironmentMetrics fields beyond the original set.

    Every field is read only if present, so packets from older firmware or
    protobuf versions that omit them are handled without error.
    """
    env = packet["decoded"]["telemetry"]["environmentMetrics"]

    # Per-channel ADC voltages (adcVoltageCh0..7).
    for ch in range(8):
        if f"adcVoltageCh{ch}" in env:
            meshtastic_telemetry_env_adc_voltage_volts.set(
                env[f"adcVoltageCh{ch}"],
                attributes={**telemetry_attributes, "channel": ch},
            )

    # Per-channel 1-wire temperatures (oneWireTemperatureCh0..7). Some protobuf
    # versions expose a single ''oneWireTemperature'' instead; both are handled.
    for ch in range(8):
        if f"oneWireTemperatureCh{ch}" in env:
            meshtastic_telemetry_env_one_wire_temperature_celsius.set(
                env[f"oneWireTemperatureCh{ch}"],
                attributes={**telemetry_attributes, "channel": ch},
            )
    if "oneWireTemperature" in env:
        meshtastic_telemetry_env_one_wire_temperature_celsius.set(
            env["oneWireTemperature"], attributes=telemetry_attributes
        )

    for key, gauge, scale in [
        ("lux", meshtastic_telemetry_env_lux_lux, 1),
        ("whiteLux", meshtastic_telemetry_env_white_lux_lux, 1),
        ("irLux", meshtastic_telemetry_env_ir_lux_lux, 1),
        ("uvLux", meshtastic_telemetry_env_uv_lux_lux, 1),
        ("windSpeed", meshtastic_telemetry_env_wind_speed_mps, 1),
        ("windGust", meshtastic_telemetry_env_wind_gust_mps, 1),
        ("windLull", meshtastic_telemetry_env_wind_lull_mps, 1),
        ("windDirection", meshtastic_telemetry_env_wind_direction_degrees, 1),
        ("rainfall1h", meshtastic_telemetry_env_rainfall_1h_millimeters, 1),
        ("rainfall24h", meshtastic_telemetry_env_rainfall_24h_millimeters, 1),
        ("soilMoisture", meshtastic_telemetry_env_soil_moisture_percent, 1),
        ("soilTemperature", meshtastic_telemetry_env_soil_temperature_celsius, 1),
        ("radiation", meshtastic_telemetry_env_radiation_cpm, 1),
        (
            "lightningStrikeCount1h",
            meshtastic_telemetry_env_lightning_strike_count_1h_total,
            1,
        ),
        ("lightningDistanceKm", meshtastic_telemetry_env_lightning_distance_km, 1),
    ]:
        _set_guarded(env, key, gauge, telemetry_attributes, scale)


def on_extended_power_metrics_telemetry(packet, telemetry_attributes):
    """Read PowerMetrics channels 4-8. Channels 1-3 keep their existing names."""
    pm = packet["decoded"]["telemetry"]["powerMetrics"]
    for ch, voltage_gauge, current_gauge in [
        (
            4,
            meshtastic_telemetry_power_ch4_voltage_volts,
            meshtastic_telemetry_power_ch4_current_amperes,
        ),
        (
            5,
            meshtastic_telemetry_power_ch5_voltage_volts,
            meshtastic_telemetry_power_ch5_current_amperes,
        ),
        (
            6,
            meshtastic_telemetry_power_ch6_voltage_volts,
            meshtastic_telemetry_power_ch6_current_amperes,
        ),
        (
            7,
            meshtastic_telemetry_power_ch7_voltage_volts,
            meshtastic_telemetry_power_ch7_current_amperes,
        ),
        (
            8,
            meshtastic_telemetry_power_ch8_voltage_volts,
            meshtastic_telemetry_power_ch8_current_amperes,
        ),
    ]:
        _set_guarded(pm, f"ch{ch}Voltage", voltage_gauge, telemetry_attributes)
        _set_guarded(pm, f"ch{ch}Current", current_gauge, telemetry_attributes, 10**-3)


def on_extended_local_stats_telemetry(packet, telemetry_attributes):
    ls = packet["decoded"]["telemetry"]["localStats"]
    for key, gauge in [
        ("uptimeSeconds", meshtastic_telemetry_local_stats_uptime_seconds),
        (
            "channelUtilization",
            meshtastic_telemetry_local_stats_channel_utilization_percent,
        ),
        ("airUtilTx", meshtastic_telemetry_local_stats_air_util_tx_percent),
        ("numPacketsTx", meshtastic_telemetry_local_stats_packets_tx_total),
        ("numPacketsRx", meshtastic_telemetry_local_stats_packets_rx_total),
        ("numPacketsRxBad", meshtastic_telemetry_local_stats_packets_rx_bad_total),
        ("numOnlineNodes", meshtastic_telemetry_local_stats_nodes_online),
        ("numTotalNodes", meshtastic_telemetry_local_stats_nodes_total),
        ("numRxDupe", meshtastic_telemetry_local_stats_packets_rx_dupe_total),
        ("numTxRelay", meshtastic_telemetry_local_stats_tx_relay_total),
        (
            "numTxRelayCanceled",
            meshtastic_telemetry_local_stats_tx_relay_canceled_total,
        ),
        ("heapTotalBytes", meshtastic_telemetry_local_stats_heap_total_bytes),
        ("heapFreeBytes", meshtastic_telemetry_local_stats_heap_free_bytes),
        ("numTxDropped", meshtastic_telemetry_local_stats_tx_dropped_total),
        ("noiseFloor", meshtastic_telemetry_local_stats_noise_floor_dbm),
    ]:
        _set_guarded(ls, key, gauge, telemetry_attributes)


def on_extended_traffic_management_stats_telemetry(packet, telemetry_attributes):
    tm = packet["decoded"]["telemetry"]["trafficManagementStats"]
    for key, gauge in [
        (
            "packetsInspected",
            meshtastic_telemetry_traffic_management_packets_inspected_total,
        ),
        (
            "positionDedupDrops",
            meshtastic_telemetry_traffic_management_position_dedup_drops_total,
        ),
        (
            "nodeinfoCacheHits",
            meshtastic_telemetry_traffic_management_nodeinfo_cache_hits_total,
        ),
        (
            "rateLimitDrops",
            meshtastic_telemetry_traffic_management_rate_limit_drops_total,
        ),
        (
            "unknownPacketDrops",
            meshtastic_telemetry_traffic_management_unknown_packet_drops_total,
        ),
        (
            "hopExhaustedPackets",
            meshtastic_telemetry_traffic_management_hop_exhausted_packets_total,
        ),
        (
            "routerHopsPreserved",
            meshtastic_telemetry_traffic_management_router_hops_preserved_total,
        ),
    ]:
        _set_guarded(tm, key, gauge, telemetry_attributes)


def on_extended_host_metrics_telemetry(packet, telemetry_attributes):
    hm = packet["decoded"]["telemetry"]["hostMetrics"]
    for key, gauge in [
        ("uptimeSeconds", meshtastic_telemetry_host_uptime_seconds),
        ("freememBytes", meshtastic_telemetry_host_freemem_bytes),
        ("diskfree1Bytes", meshtastic_telemetry_host_diskfree1_bytes),
        ("diskfree2Bytes", meshtastic_telemetry_host_diskfree2_bytes),
        ("diskfree3Bytes", meshtastic_telemetry_host_diskfree3_bytes),
        ("load1", meshtastic_telemetry_host_load1),
        ("load5", meshtastic_telemetry_host_load5),
        ("load15", meshtastic_telemetry_host_load15),
    ]:
        _set_guarded(hm, key, gauge, telemetry_attributes)


def on_extended_health_metrics_telemetry(packet, telemetry_attributes):
    he = packet["decoded"]["telemetry"]["healthMetrics"]
    for key, gauge in [
        ("heartBpm", meshtastic_telemetry_health_heart_bpm),
        ("spO2", meshtastic_telemetry_health_spo2_percent),
        ("temperature", meshtastic_telemetry_health_temperature_celsius),
    ]:
        _set_guarded(he, key, gauge, telemetry_attributes)


def on_device_metrics_telemetry(packet, telemetry, attributes):
    logger.info(f"MeshPacket {packet['id']} is device metrics telemetry")
    device_metrics = telemetry.get("deviceMetrics", {})
    _set_guarded(
        device_metrics,
        "batteryLevel",
        meshtastic_telemetry_device_battery_level_percent,
        attributes,
    )
    _set_guarded(
        device_metrics,
        "voltage",
        meshtastic_telemetry_device_voltage_volts,
        attributes,
    )
    _set_guarded(
        device_metrics,
        "channelUtilization",
        meshtastic_telemetry_device_channel_utilization_percent,
        attributes,
    )
    _set_guarded(
        device_metrics,
        "airUtilTx",
        meshtastic_telemetry_device_air_util_tx_percent,
        attributes,
    )


def on_meshtastic_telemetry_app(packet, source_long_name, source_short_name):
    # `telemetry` is a library-injected convenience field, not a `Data` protobuf
    # field, so fall back to decoding the raw payload when it is absent.
    telemetry = decode_subpacket(
        packet["decoded"], "telemetry", telemetry_pb2.Telemetry
    )
    if telemetry is None:
        logger.info(
            f"MeshPacket {packet['id']} is a Telemetry packet without decodable metrics, ignoring"
        )
        return
    logger.debug(
        f"Received MeshPacket {packet['id']} with Telemetry `{json.dumps(telemetry, default=repr)}`"
    )
    source = packet["decoded"].get("source", packet["from"])
    telemetry_attributes = {
        "source": source or "unknown",
        "source_long_name": source_long_name or "unknown",
        "source_short_name": source_short_name or "unknown",
    }
    if "deviceMetrics" in telemetry:
        on_device_metrics_telemetry(packet, telemetry, telemetry_attributes)
        return

    if "environmentMetrics" in telemetry:
        logger.info(f"MeshPacket {packet['id']} is environment metrics telemetry")
        if "temperature" in telemetry["environmentMetrics"]:
            meshtastic_telemetry_env_temperature_celsius.set(
                telemetry["environmentMetrics"]["temperature"],
                attributes=telemetry_attributes,
            )
        if "relativeHumidity" in telemetry["environmentMetrics"]:
            meshtastic_telemetry_env_relative_humidity_percent.set(
                telemetry["environmentMetrics"]["relativeHumidity"],
                attributes=telemetry_attributes,
            )
        if "barometricPressure" in telemetry["environmentMetrics"]:
            meshtastic_telemetry_env_barometric_pressure_pascal.set(
                telemetry["environmentMetrics"]["barometricPressure"] * 10**2,
                attributes=telemetry_attributes,
            )
        if "gasResistance" in telemetry["environmentMetrics"]:
            meshtastic_telemetry_env_gas_resistance_ohms.set(
                telemetry["environmentMetrics"]["gasResistance"] / 10**6,
                attributes=telemetry_attributes,
            )
        if "voltage" in telemetry["environmentMetrics"]:
            meshtastic_telemetry_env_voltage_volts.set(
                telemetry["environmentMetrics"]["voltage"],
                attributes=telemetry_attributes,
            )
        if "current" in telemetry["environmentMetrics"]:
            meshtastic_telemetry_env_current_amperes.set(
                telemetry["environmentMetrics"]["current"] * 10**-3,
                attributes=telemetry_attributes,
            )
        on_extended_environment_metrics_telemetry(packet, telemetry_attributes)
    if "airQualityMetrics" in telemetry:
        logger.info(f"MeshPacket {packet['id']} is air quality metrics telemetry")
        meshtastic_telemetry_air_quality_pm10_standard.set(
            telemetry["airQualityMetrics"]["pm10_standard"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_pm25_standard.set(
            telemetry["airQualityMetrics"]["pm25_standard"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_pm100_standard.set(
            telemetry["airQualityMetrics"]["pm100_standard"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_pm10_environmental.set(
            telemetry["airQualityMetrics"]["pm10_environmental"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_pm25_environmental.set(
            telemetry["airQualityMetrics"]["pm25_environmental"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_pm100_environmental.set(
            telemetry["airQualityMetrics"]["pm100_environmental"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_particles_03um.set(
            telemetry["airQualityMetrics"]["particles_03um"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_particles_05um.set(
            telemetry["airQualityMetrics"]["particles_05um"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_particles_10um.set(
            telemetry["airQualityMetrics"]["particles_10um"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_particles_25um.set(
            telemetry["airQualityMetrics"]["particles_25um"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_particles_50um.set(
            telemetry["airQualityMetrics"]["particles_50um"],
            attributes=telemetry_attributes,
        )
        meshtastic_telemetry_air_quality_particles_100um.set(
            telemetry["airQualityMetrics"]["particles_100um"],
            attributes=telemetry_attributes,
        )
    if "powerMetrics" in telemetry:
        logger.info(f"MeshPacket {packet['id']} is power metrics telemetry")
        # Guard each read: a message may arrive without some (or all) of the
        # channels present, in which case those metrics are simply not set.
        _set_guarded(
            telemetry["powerMetrics"],
            "ch1_voltage",
            meshtastic_telemetry_power_ch1_voltage_volts,
            telemetry_attributes,
        )
        _set_guarded(
            telemetry["powerMetrics"],
            "ch1_current",
            meshtastic_telemetry_power_ch1_current_amperes,
            telemetry_attributes,
            10**-3,
        )
        _set_guarded(
            telemetry["powerMetrics"],
            "ch2_voltage",
            meshtastic_telemetry_power_ch2_voltage_volts,
            telemetry_attributes,
        )
        _set_guarded(
            telemetry["powerMetrics"],
            "ch2_current",
            meshtastic_telemetry_power_ch2_current_amperes,
            telemetry_attributes,
            10**-3,
        )
        _set_guarded(
            telemetry["powerMetrics"],
            "ch3_voltage",
            meshtastic_telemetry_power_ch3_voltage_volts,
            telemetry_attributes,
        )
        _set_guarded(
            telemetry["powerMetrics"],
            "ch3_current",
            meshtastic_telemetry_power_ch3_current_amperes,
            telemetry_attributes,
            10**-3,
        )
        on_extended_power_metrics_telemetry(packet, telemetry_attributes)
    if "localStats" in telemetry:
        logger.info(f"MeshPacket {packet['id']} is local stats telemetry")
        on_extended_local_stats_telemetry(packet, telemetry_attributes)
    if "trafficManagementStats" in telemetry:
        logger.info(f"MeshPacket {packet['id']} is traffic management stats telemetry")
        on_extended_traffic_management_stats_telemetry(packet, telemetry_attributes)
    if "hostMetrics" in telemetry:
        logger.info(f"MeshPacket {packet['id']} is host metrics telemetry")
        on_extended_host_metrics_telemetry(packet, telemetry_attributes)
    if "healthMetrics" in telemetry:
        logger.info(f"MeshPacket {packet['id']} is health metrics telemetry")
        on_extended_health_metrics_telemetry(packet, telemetry_attributes)
