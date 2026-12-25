from opentelemetry import metrics

meter = metrics.get_meter("meshtastic_prometheus_exporter")

meshtastic_mesh_packets_total = meter.create_counter(
    name="meshtastic_mesh_packets_total",
)

meshtastic_node_info_last_heard_timestamp_seconds = meter.create_gauge(
    name="meshtastic_node_info_last_heard_timestamp_seconds",
)

meshtastic_neighbor_info_snr_decibels = meter.create_gauge(
    name="meshtastic_neighbor_info_snr_decibels",
)

meshtastic_neighbor_info_last_rx_time = meter.create_gauge(
    name="meshtastic_neighbor_info_last_rx_time",
)

meshtastic_telemetry_device_battery_level_percent = meter.create_gauge(
    name="meshtastic_telemetry_device_battery_level_percent",
)

meshtastic_telemetry_device_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_device_voltage_volts",
)

meshtastic_telemetry_device_channel_utilization_percent = meter.create_gauge(
    name="meshtastic_telemetry_device_channel_utilization_percent",
)

meshtastic_telemetry_device_air_util_tx_percent = meter.create_gauge(
    name="meshtastic_telemetry_device_air_util_tx_percent",
)

meshtastic_telemetry_env_temperature_celsius = meter.create_gauge(
    name="meshtastic_telemetry_env_temperature_celsius",
)

meshtastic_telemetry_env_relative_humidity_percent = meter.create_gauge(
    name="meshtastic_telemetry_env_relative_humidity_percent",
)

meshtastic_telemetry_env_barometric_pressure_pascal = meter.create_gauge(
    name="meshtastic_telemetry_env_barometric_pressure_pascal",
)

meshtastic_telemetry_env_gas_resistance_ohms = meter.create_gauge(
    name="meshtastic_telemetry_env_gas_resistance_ohms",
)

meshtastic_telemetry_env_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_env_voltage_volts",
)

meshtastic_telemetry_env_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_env_current_amperes",
)

meshtastic_telemetry_power_ch1_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch1_voltage_volts",
)

meshtastic_telemetry_power_ch1_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch1_current_amperes",
)

meshtastic_telemetry_power_ch2_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch2_voltage_volts",
)

meshtastic_telemetry_power_ch2_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch2_current_amperes",
)

meshtastic_telemetry_power_ch3_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch3_voltage_volts",
)

meshtastic_telemetry_power_ch3_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch3_current_amperes",
)

meshtastic_telemetry_air_quality_pm10_standard = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_pm10_standard",
)

meshtastic_telemetry_air_quality_pm25_standard = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_pm25_standard",
)

meshtastic_telemetry_air_quality_pm100_standard = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_pm100_standard",
)

meshtastic_telemetry_air_quality_pm10_environmental = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_pm10_environmental",
)

meshtastic_telemetry_air_quality_pm25_environmental = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_pm25_environmental",
)

meshtastic_telemetry_air_quality_pm100_environmental = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_pm100_environmental",
)

meshtastic_telemetry_air_quality_particles_03um = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_particles_03um",
)

meshtastic_telemetry_air_quality_particles_05um = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_particles_05um",
)

meshtastic_telemetry_air_quality_particles_10um = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_particles_10um",
)

meshtastic_telemetry_air_quality_particles_25um = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_particles_25um",
)

meshtastic_telemetry_air_quality_particles_50um = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_particles_50um",
)

meshtastic_telemetry_air_quality_particles_100um = meter.create_gauge(
    name="meshtastic_telemetry_air_quality_particles_100um",
)

# ---------------------------------------------------------------------------
# Extended telemetry metrics.
#
# These gauges are only ever populated when the corresponding field is present
# in the incoming MeshPacket. Old firmware, other protobuf versions and partial
# telemetry messages simply omit the fields, and no metric is set. Nothing here
# changes the behaviour for packets that do not carry these fields.
# ---------------------------------------------------------------------------

# EnvironmentMetrics extras: per-channel ADC voltages and 1-wire temperatures.
meshtastic_telemetry_env_adc_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_env_adc_voltage_volts",
)

meshtastic_telemetry_env_one_wire_temperature_celsius = meter.create_gauge(
    name="meshtastic_telemetry_env_one_wire_temperature_celsius",
)

# EnvironmentMetrics extras: single-value sensors.
meshtastic_telemetry_env_lux_lux = meter.create_gauge(
    name="meshtastic_telemetry_env_lux_lux",
)

meshtastic_telemetry_env_white_lux_lux = meter.create_gauge(
    name="meshtastic_telemetry_env_white_lux_lux",
)

meshtastic_telemetry_env_ir_lux_lux = meter.create_gauge(
    name="meshtastic_telemetry_env_ir_lux_lux",
)

meshtastic_telemetry_env_uv_lux_lux = meter.create_gauge(
    name="meshtastic_telemetry_env_uv_lux_lux",
)

meshtastic_telemetry_env_wind_speed_mps = meter.create_gauge(
    name="meshtastic_telemetry_env_wind_speed_mps",
)

meshtastic_telemetry_env_wind_gust_mps = meter.create_gauge(
    name="meshtastic_telemetry_env_wind_gust_mps",
)

meshtastic_telemetry_env_wind_lull_mps = meter.create_gauge(
    name="meshtastic_telemetry_env_wind_lull_mps",
)

meshtastic_telemetry_env_wind_direction_degrees = meter.create_gauge(
    name="meshtastic_telemetry_env_wind_direction_degrees",
)

meshtastic_telemetry_env_rainfall_1h_millimeters = meter.create_gauge(
    name="meshtastic_telemetry_env_rainfall_1h_millimeters",
)

meshtastic_telemetry_env_rainfall_24h_millimeters = meter.create_gauge(
    name="meshtastic_telemetry_env_rainfall_24h_millimeters",
)

meshtastic_telemetry_env_soil_moisture_percent = meter.create_gauge(
    name="meshtastic_telemetry_env_soil_moisture_percent",
)

meshtastic_telemetry_env_soil_temperature_celsius = meter.create_gauge(
    name="meshtastic_telemetry_env_soil_temperature_celsius",
)

meshtastic_telemetry_env_radiation_cpm = meter.create_gauge(
    name="meshtastic_telemetry_env_radiation_cpm",
)

meshtastic_telemetry_env_lightning_strike_count_1h_total = meter.create_gauge(
    name="meshtastic_telemetry_env_lightning_strike_count_1h_total",
)

meshtastic_telemetry_env_lightning_distance_km = meter.create_gauge(
    name="meshtastic_telemetry_env_lightning_distance_km",
)

# PowerMetrics extras (channels 4-8; channels 1-3 keep their existing names).
meshtastic_telemetry_power_ch4_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch4_voltage_volts",
)

meshtastic_telemetry_power_ch4_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch4_current_amperes",
)

meshtastic_telemetry_power_ch5_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch5_voltage_volts",
)

meshtastic_telemetry_power_ch5_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch5_current_amperes",
)

meshtastic_telemetry_power_ch6_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch6_voltage_volts",
)

meshtastic_telemetry_power_ch6_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch6_current_amperes",
)

meshtastic_telemetry_power_ch7_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch7_voltage_volts",
)

meshtastic_telemetry_power_ch7_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch7_current_amperes",
)

meshtastic_telemetry_power_ch8_voltage_volts = meter.create_gauge(
    name="meshtastic_telemetry_power_ch8_voltage_volts",
)

meshtastic_telemetry_power_ch8_current_amperes = meter.create_gauge(
    name="meshtastic_telemetry_power_ch8_current_amperes",
)

# LocalStats (local mesh statistics reported by a node).
meshtastic_telemetry_local_stats_uptime_seconds = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_uptime_seconds",
)

meshtastic_telemetry_local_stats_channel_utilization_percent = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_channel_utilization_percent",
)

meshtastic_telemetry_local_stats_air_util_tx_percent = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_air_util_tx_percent",
)

meshtastic_telemetry_local_stats_packets_tx_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_packets_tx_total",
)

meshtastic_telemetry_local_stats_packets_rx_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_packets_rx_total",
)

meshtastic_telemetry_local_stats_packets_rx_bad_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_packets_rx_bad_total",
)

meshtastic_telemetry_local_stats_nodes_online = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_nodes_online",
)

meshtastic_telemetry_local_stats_nodes_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_nodes_total",
)

meshtastic_telemetry_local_stats_packets_rx_dupe_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_packets_rx_dupe_total",
)

meshtastic_telemetry_local_stats_tx_relay_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_tx_relay_total",
)

meshtastic_telemetry_local_stats_tx_relay_canceled_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_tx_relay_canceled_total",
)

meshtastic_telemetry_local_stats_heap_total_bytes = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_heap_total_bytes",
)

meshtastic_telemetry_local_stats_heap_free_bytes = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_heap_free_bytes",
)

meshtastic_telemetry_local_stats_tx_dropped_total = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_tx_dropped_total",
)

meshtastic_telemetry_local_stats_noise_floor_dbm = meter.create_gauge(
    name="meshtastic_telemetry_local_stats_noise_floor_dbm",
)

# TrafficManagementStats.
meshtastic_telemetry_traffic_management_packets_inspected_total = meter.create_gauge(
    name="meshtastic_telemetry_traffic_management_packets_inspected_total",
)

meshtastic_telemetry_traffic_management_position_dedup_drops_total = meter.create_gauge(
    name="meshtastic_telemetry_traffic_management_position_dedup_drops_total",
)

meshtastic_telemetry_traffic_management_nodeinfo_cache_hits_total = meter.create_gauge(
    name="meshtastic_telemetry_traffic_management_nodeinfo_cache_hits_total",
)

meshtastic_telemetry_traffic_management_rate_limit_drops_total = meter.create_gauge(
    name="meshtastic_telemetry_traffic_management_rate_limit_drops_total",
)

meshtastic_telemetry_traffic_management_unknown_packet_drops_total = meter.create_gauge(
    name="meshtastic_telemetry_traffic_management_unknown_packet_drops_total",
)

meshtastic_telemetry_traffic_management_hop_exhausted_packets_total = (
    meter.create_gauge(
        name="meshtastic_telemetry_traffic_management_hop_exhausted_packets_total",
    )
)

meshtastic_telemetry_traffic_management_router_hops_preserved_total = (
    meter.create_gauge(
        name="meshtastic_telemetry_traffic_management_router_hops_preserved_total",
    )
)

# HostMetrics (linux host telemetry).
meshtastic_telemetry_host_uptime_seconds = meter.create_gauge(
    name="meshtastic_telemetry_host_uptime_seconds",
)

meshtastic_telemetry_host_freemem_bytes = meter.create_gauge(
    name="meshtastic_telemetry_host_freemem_bytes",
)

meshtastic_telemetry_host_diskfree1_bytes = meter.create_gauge(
    name="meshtastic_telemetry_host_diskfree1_bytes",
)

meshtastic_telemetry_host_diskfree2_bytes = meter.create_gauge(
    name="meshtastic_telemetry_host_diskfree2_bytes",
)

meshtastic_telemetry_host_diskfree3_bytes = meter.create_gauge(
    name="meshtastic_telemetry_host_diskfree3_bytes",
)

meshtastic_telemetry_host_load1 = meter.create_gauge(
    name="meshtastic_telemetry_host_load1",
)

meshtastic_telemetry_host_load5 = meter.create_gauge(
    name="meshtastic_telemetry_host_load5",
)

meshtastic_telemetry_host_load15 = meter.create_gauge(
    name="meshtastic_telemetry_host_load15",
)

# HealthMetrics (wearables).
meshtastic_telemetry_health_heart_bpm = meter.create_gauge(
    name="meshtastic_telemetry_health_heart_bpm",
)

meshtastic_telemetry_health_spo2_percent = meter.create_gauge(
    name="meshtastic_telemetry_health_spo2_percent",
)

meshtastic_telemetry_health_temperature_celsius = meter.create_gauge(
    name="meshtastic_telemetry_health_temperature_celsius",
)
