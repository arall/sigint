"""agent.json loader."""
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Optional


DEFAULT_CONF_PATH = "configs/agent.json"


@dataclass
class AgentConfig:
    agent_id: str
    meshtastic_port: Optional[str]
    # Set instead of meshtastic_port when the radio is driven by a local
    # meshtasticd over its TCP API (SPI LoRa HATs — HackerGadgets RPI-AIO,
    # MeshAdv, RAK6421 — have no USB-CDC port). Usually "localhost".
    meshtastic_host: Optional[str] = None
    meshtastic_tcp_port: int = 4403
    mesh_channel_index: int = 0
    state_dir: str = "/var/lib/sigint"
    gps_port: Optional[str] = None
    # "meshtastic" → pull position from the radio (T-Echo, Heltec Tracker).
    # "static"    → use static_position; useful for indoor deployments
    #               where GPS can't lock.
    # None        → traditional flow (NMEA serial via gps_port, written
    #               by scanner).
    gps_source: Optional[str] = None
    # Used when gps_source == "static": surveyed position of the node.
    # Stored as {"lat": float, "lon": float} in agent.json.
    static_position: Optional[dict] = None

    @classmethod
    def load(cls, path: str = DEFAULT_CONF_PATH) -> "AgentConfig":
        data: dict = {}
        if os.path.exists(path):
            with open(path) as f:
                data = json.load(f)
        return cls(
            agent_id=data.get("agent_id") or os.environ.get("SIGINT_AGENT_ID", "N00"),
            meshtastic_port=data.get("meshtastic_port") or os.environ.get("SIGINT_MESHTASTIC_PORT"),
            meshtastic_host=data.get("meshtastic_host") or os.environ.get("SIGINT_MESHTASTIC_HOST"),
            meshtastic_tcp_port=int(data.get("meshtastic_tcp_port", 4403)),
            mesh_channel_index=int(data.get("mesh_channel_index", 0)),
            state_dir=data.get("state_dir", "/var/lib/sigint"),
            gps_port=data.get("gps_port"),
            gps_source=data.get("gps_source"),
            static_position=data.get("static_position"),
        )
