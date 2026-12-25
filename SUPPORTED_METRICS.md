# Supported metrics

| Name                                                    | Type    |
|---------------------------------------------------------|---------|
| meshtastic_mesh_packets_total                           | counter |
| meshtastic_node_info_last_heard_timestamp_seconds       | gauge   |
| meshtastic_neighbor_info_snr_decibels                   | gauge   |
| meshtastic_neighbor_info_last_rx_time                   | gauge   |
| meshtastic_telemetry_device_battery_level_percent       | gauge   |
| meshtastic_telemetry_device_voltage_volts               | gauge   |
| meshtastic_telemetry_device_channel_utilization_percent | gauge   |
| meshtastic_telemetry_device_air_util_tx_percent         | gauge   |
| meshtastic_telemetry_env_temperature_celsius            | gauge   |
| meshtastic_telemetry_env_relative_humidity_percent      | gauge   |
| meshtastic_telemetry_env_barometric_pressure_pascal     | gauge   |
| meshtastic_telemetry_env_gas_resistance_ohms            | gauge   |
| meshtastic_telemetry_env_voltage_volts                  | gauge   |
| meshtastic_telemetry_env_current_amperes                | gauge   |
| meshtastic_telemetry_power_ch1_voltage_volts            | gauge   |
| meshtastic_telemetry_power_ch1_current_amperes          | gauge   |
| meshtastic_telemetry_power_ch2_voltage_volts            | gauge   |
| meshtastic_telemetry_power_ch2_current_amperes          | gauge   |
| meshtastic_telemetry_power_ch3_voltage_volts            | gauge   |
| meshtastic_telemetry_power_ch3_current_amperes          | gauge   |

## Air quality metrics

:interrobang: Who knows which units these are, please submit a PR/issue

| Name                                                 | Type  |
|------------------------------------------------------|-------|
| meshtastic_telemetry_air_quality_pm10_standard       | gauge |
| meshtastic_telemetry_air_quality_pm25_standard       | gauge |
| meshtastic_telemetry_air_quality_pm100_standard      | gauge |
| meshtastic_telemetry_air_quality_pm10_environmental  | gauge |
| meshtastic_telemetry_air_quality_pm25_environmental  | gauge |
| meshtastic_telemetry_air_quality_pm100_environmental | gauge |
| meshtastic_telemetry_air_quality_particles_03um      | gauge |
| meshtastic_telemetry_air_quality_particles_05um      | gauge |
| meshtastic_telemetry_air_quality_particles_10um      | gauge |
| meshtastic_telemetry_air_quality_particles_25um      | gauge |
| meshtastic_telemetry_air_quality_particles_50um      | gauge |
| meshtastic_telemetry_air_quality_particles_100um     | gauge |

## Additional telemetry metrics

The metrics below are collected automatically. They are only populated when the
corresponding field is present in an incoming `MeshPacket`; older firmware, other
protobuf versions and partial telemetry messages that omit the fields simply produce
no sample, and no error.

| Name                                                                 | Type  |
|----------------------------------------------------------------------|-------|
| meshtastic_telemetry_env_adc_voltage_volts                           | gauge |
| meshtastic_telemetry_env_one_wire_temperature_celsius                | gauge |
| meshtastic_telemetry_env_lux_lux                                     | gauge |
| meshtastic_telemetry_env_white_lux_lux                               | gauge |
| meshtastic_telemetry_env_ir_lux_lux                                  | gauge |
| meshtastic_telemetry_env_uv_lux_lux                                  | gauge |
| meshtastic_telemetry_env_wind_speed_mps                              | gauge |
| meshtastic_telemetry_env_wind_gust_mps                               | gauge |
| meshtastic_telemetry_env_wind_lull_mps                               | gauge |
| meshtastic_telemetry_env_wind_direction_degrees                      | gauge |
| meshtastic_telemetry_env_rainfall_1h_millimeters                     | gauge |
| meshtastic_telemetry_env_rainfall_24h_millimeters                    | gauge |
| meshtastic_telemetry_env_soil_moisture_percent                       | gauge |
| meshtastic_telemetry_env_soil_temperature_celsius                    | gauge |
| meshtastic_telemetry_env_radiation_cpm                               | gauge |
| meshtastic_telemetry_env_lightning_strike_count_1h_total             | gauge |
| meshtastic_telemetry_env_lightning_distance_km                       | gauge |
| meshtastic_telemetry_power_ch4_voltage_volts                         | gauge |
| meshtastic_telemetry_power_ch4_current_amperes                       | gauge |
| meshtastic_telemetry_power_ch5_voltage_volts                         | gauge |
| meshtastic_telemetry_power_ch5_current_amperes                       | gauge |
| meshtastic_telemetry_power_ch6_voltage_volts                         | gauge |
| meshtastic_telemetry_power_ch6_current_amperes                       | gauge |
| meshtastic_telemetry_power_ch7_voltage_volts                         | gauge |
| meshtastic_telemetry_power_ch7_current_amperes                       | gauge |
| meshtastic_telemetry_power_ch8_voltage_volts                         | gauge |
| meshtastic_telemetry_power_ch8_current_amperes                       | gauge |
| meshtastic_telemetry_local_stats_uptime_seconds                      | gauge |
| meshtastic_telemetry_local_stats_channel_utilization_percent         | gauge |
| meshtastic_telemetry_local_stats_air_util_tx_percent                 | gauge |
| meshtastic_telemetry_local_stats_packets_tx_total                    | gauge |
| meshtastic_telemetry_local_stats_packets_rx_total                    | gauge |
| meshtastic_telemetry_local_stats_packets_rx_bad_total                | gauge |
| meshtastic_telemetry_local_stats_nodes_online                        | gauge |
| meshtastic_telemetry_local_stats_nodes_total                         | gauge |
| meshtastic_telemetry_local_stats_packets_rx_dupe_total               | gauge |
| meshtastic_telemetry_local_stats_tx_relay_total                      | gauge |
| meshtastic_telemetry_local_stats_tx_relay_canceled_total             | gauge |
| meshtastic_telemetry_local_stats_heap_total_bytes                    | gauge |
| meshtastic_telemetry_local_stats_heap_free_bytes                     | gauge |
| meshtastic_telemetry_local_stats_tx_dropped_total                    | gauge |
| meshtastic_telemetry_local_stats_noise_floor_dbm                     | gauge |
| meshtastic_telemetry_traffic_management_packets_inspected_total      | gauge |
| meshtastic_telemetry_traffic_management_position_dedup_drops_total   | gauge |
| meshtastic_telemetry_traffic_management_nodeinfo_cache_hits_total    | gauge |
| meshtastic_telemetry_traffic_management_rate_limit_drops_total       | gauge |
| meshtastic_telemetry_traffic_management_unknown_packet_drops_total   | gauge |
| meshtastic_telemetry_traffic_management_hop_exhausted_packets_total  | gauge |
| meshtastic_telemetry_traffic_management_router_hops_preserved_total  | gauge |
| meshtastic_telemetry_host_uptime_seconds                             | gauge |
| meshtastic_telemetry_host_freemem_bytes                              | gauge |
| meshtastic_telemetry_host_diskfree1_bytes                            | gauge |
| meshtastic_telemetry_host_diskfree2_bytes                            | gauge |
| meshtastic_telemetry_host_diskfree3_bytes                            | gauge |
| meshtastic_telemetry_host_load1                                      | gauge |
| meshtastic_telemetry_host_load5                                      | gauge |
| meshtastic_telemetry_host_load15                                     | gauge |
| meshtastic_telemetry_health_heart_bpm                                | gauge |
| meshtastic_telemetry_health_spo2_percent                             | gauge |
| meshtastic_telemetry_health_temperature_celsius                      | gauge |
