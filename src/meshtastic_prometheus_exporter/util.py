import base64
import binascii

from cachetools import TTLCache
from google.protobuf.message import DecodeError
from google.protobuf.json_format import MessageToDict


def decode_subpacket(decoded: dict, key: str, message_type):
    """Return the decoded sub-message ``key`` from a MeshPacket's ``decoded`` dict.

    The meshtastic library *usually* populates a convenience field (e.g. ``user``
    for ``NODEINFO_APP``, ``telemetry`` for ``TELEMETRY_APP``) directly on the
    ``Data`` dict. However ``Data`` has no such protobuf field: those keys are
    injected by the library only when it decodes the payload itself. When it does
    not (e.g. the packet arrives still encoded by a gateway, or a different
    meshtastic version handles it differently), only the raw base64 ``payload``
    is present.

    This helper falls back to decoding that payload into ``message_type`` so a
    valid packet is not dropped just because the convenience field is missing.
    Returns ``None`` when there is nothing decodable.
    """
    value = decoded.get(key)
    if value is not None:
        return value

    payload = decoded.get("payload")
    if not payload:
        return None

    try:
        # MessageToDict serialises bytes as base64 strings.
        raw = base64.b64decode(payload) if isinstance(payload, str) else payload
        return MessageToDict(message_type.FromString(raw))
    except (DecodeError, binascii.Error, ValueError, TypeError):
        return None


def get_decoded_node_metadata_from_cache(cache, node: float, metadata: str):
    node_data = cache.get(node)
    if not node_data:
        return "unknown"
    v = node_data.get(metadata)
    if v is None:
        return "unknown"
    return v


def save_node_metadata_in_cache(cache, node: float, node_info: dict, ex=3600 * 72):
    cache[node] = {
        "long_name": node_info.get("longName", "unknown"),
        "short_name": node_info.get("shortName", "unknown"),
        "hw_model": node_info.get("hwModel", "unknown"),
        "is_licensed": str(node_info.get("isLicensed", False)),
    }
    # TTL is managed by cachetools, so 'ex' is set at cache creation
