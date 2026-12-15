"""Opt-in Matter controls through Home Assistant Core."""
import json
import re

TEMPLATE = """
{% set allowed = integration_entities('matter') %}
{% set ns = namespace(rows=[]) %}
{% for id in ENTITIES if id in allowed %}
{% set ns.rows = ns.rows + [dict(id=id, name=state_attr(id,'friendly_name'),
  state=states(id), brightness=state_attr(id,'brightness'),
  color=state_attr(id,'rgb_color'), modes=state_attr(id,'supported_color_modes'))] %}
{% endfor %}
{{ ns.rows | to_json }}
"""


class Matter:
    def __init__(self, configured, request):
        self.request = request
        self.entities = sorted({item.strip() for item in (configured or "").split(",")
                                if re.fullmatch(r"(light|switch)\.[a-z0-9_]{1,120}", item.strip())})

    async def inventory(self, entity=None):
        if not self.entities:
            return []
        ids = self.entities if entity is None else [entity]
        if entity is not None and entity not in self.entities:
            raise ValueError("Unconfigured entity")
        template = TEMPLATE.replace("ENTITIES", json.dumps(ids))
        rows = json.loads(await self.request("template", {"template": template}))
        found = {row["id"]: row for row in rows}
        records = []
        for key in ids:
            row = found.get(key, {})
            outlet = key.startswith("switch.")
            modes = set(row.get("modes") or []) if not outlet else set()
            level = row.get("brightness")
            online = row.get("state") in ("on", "off")
            profile = {"id": key, "name": row.get("name") or key, "outlet": outlet,
                       "capabilities": {"power": True, "brightness": bool(modes - {"onoff", "unknown"}),
                                        "rgb": bool(modes & {"hs", "xy", "rgb", "rgbw", "rgbww"})},
                       "state": {"on": row["state"] == "on" if online else None,
                                 "brightness": round(level * 100 / 255) if level is not None else None,
                                 "color": row.get("color")}}
            records.append({"id": key, "address": "Home Assistant",
                            "status": "online" if online else "unavailable", "lights": [profile]})
        return records

    async def control(self, entity, action, value):
        record, = await self.inventory(entity)
        capability = {"power": "power", "brightness": "brightness", "color": "rgb"}[action]
        if record["status"] != "online" or not record["lights"][0]["capabilities"][capability]:
            raise ValueError("Unsupported Matter command")
        service = "turn_off" if action == "power" and not value else "turn_on"
        payload = {"entity_id": entity}
        if action != "power":
            payload[{"brightness": "brightness_pct", "color": "rgb_color"}[action]] = value
        await self.request(f"services/{entity.split('.')[0]}/{service}", payload)
