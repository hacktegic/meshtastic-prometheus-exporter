import logging
import json
from meshtastic.protobuf import mesh_pb2
from meshtastic_prometheus_exporter.util import (
    decode_subpacket,
    get_decoded_node_metadata_from_cache,
)
from meshtastic_prometheus_exporter.metrics import *

logger = logging.getLogger("meshtastic_prometheus_exporter")


def on_meshtastic_neighborinfo_app(cache, packet, source_long_name, source_short_name):
    # `neighborinfo` is a library-injected convenience field, not a `Data`
    # protobuf field, so fall back to decoding the raw payload when it is absent.
    neighbor_info = decode_subpacket(
        packet["decoded"], "neighborinfo", mesh_pb2.NeighborInfo
    )
    if neighbor_info is None:
        logger.info(
            f"MeshPacket {packet['id']} is a NeighborInfo packet without decodable neighbours, ignoring"
        )
        return
    logger.debug(
        f"Received MeshPacket {packet['id']} with NeighborInfo `{json.dumps(neighbor_info, default=repr)}`"
    )

    source = neighbor_info.get("nodeId")
    neighbor_info_attributes = {
        "source": source,
        "source_long_name": source_long_name,
        "source_short_name": source_short_name,
    }
    for n in neighbor_info.get("neighbors", []):
        neighbor_source = n.get("nodeId")
        if "snr" not in n:
            continue

        neighbor_info_attributes["neighbor_source"] = neighbor_source or "unknown"
        neighbor_info_attributes["neighbor_source_long_name"] = (
            get_decoded_node_metadata_from_cache(cache, neighbor_source, "long_name")
            if source
            else "unknown"
        )
        neighbor_info_attributes["neighbor_source_short_name"] = (
            get_decoded_node_metadata_from_cache(cache, neighbor_source, "short_name")
            if source
            else "unknown"
        )

        meshtastic_neighbor_info_snr_decibels.set(
            n["snr"], attributes=neighbor_info_attributes
        )
        # https://buf.build/meshtastic/protobufs/file/main:meshtastic/mesh.proto#L1795
        # meshtastic_neighbor_info_last_rx_time.set(
        #     n["rxTime"], attributes=neighbor_info_attributes
        # )
