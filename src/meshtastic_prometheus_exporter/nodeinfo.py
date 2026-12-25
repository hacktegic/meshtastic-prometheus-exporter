import logging
import time
from meshtastic.protobuf import mesh_pb2
from meshtastic_prometheus_exporter.metrics import *
import json
from meshtastic_prometheus_exporter.util import (
    decode_subpacket,
    save_node_metadata_in_cache,
)

logger = logging.getLogger("meshtastic_prometheus_exporter")


def on_meshtastic_nodeinfo_app(cache, packet):
    # `user` is a library-injected convenience field, not a `Data` protobuf
    # field, so fall back to decoding the raw payload when it is absent.
    node_info = decode_subpacket(packet["decoded"], "user", mesh_pb2.User)
    if node_info is None:
        logger.info(
            f"MeshPacket {packet['id']} is a NodeInfo packet without a decodable User, ignoring"
        )
        return

    logger.debug(
        f"Received MeshPacket {packet['id']} with NodeInfo `{json.dumps(node_info, default=repr)}`"
    )

    source = packet["decoded"].get("source", packet["from"])

    if source:
        save_node_metadata_in_cache(cache, source, node_info)

    node_info_attributes = {
        "source": source,
        "user": node_info.get("id", "unknown"),
        "source_long_name": node_info.get("longName", "unknown"),
        "source_short_name": node_info.get("shortName", "unknown"),
        "is_licensed": str(node_info.get("isLicensed", 0)),
    }
    meshtastic_node_info_last_heard_timestamp_seconds.set(
        time.time(), attributes=node_info_attributes
    )
