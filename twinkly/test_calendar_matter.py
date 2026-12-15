import asyncio
from datetime import datetime
import json
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, Mock

from modules.calendar_shows import tick, due
from modules.lighting import Lighting
from modules.matter import Matter


class CalendarTest(unittest.IsolatedAsyncioTestCase):
    async def test_repeated_hour_and_restart(self):
        row = dict(kind="show", target="x", date="2025-10-26", time="02:30",
                   repeat="yearly", zone="Europe/Amsterdam")
        state = {"calendar": {"a": row}, "shows": {"x": {"name": "Autumn"}}}
        load = AsyncMock(return_value=state)
        save = AsyncMock(side_effect=state.update)
        player = SimpleNamespace(task=None, start=Mock())
        for hour in ("00", "01"):
            await tick(datetime.fromisoformat(f"2025-10-26T{hour}:30:00+00:00"),
                       asyncio.Lock(), load, save, player, None)
        player.start.assert_called_once_with(state["shows"]["x"])
        self.assertEqual(state["calendar"]["a"]["result"], "started")
        self.assertIsNone(due(row, datetime.fromisoformat("2025-10-27T01:30:00+00:00")))
        player.task = True
        await tick(datetime.fromisoformat("2026-10-26T01:30:00+00:00"),
                   asyncio.Lock(), load, save, player, None)
        self.assertEqual(state["calendar"]["a"]["result"], "busy")

    async def test_daily_room_scene(self):
        state = {"calendar": {"a": dict(kind="scene", target="x", group="hall", date="2025-10-26",
                                        time="18:30", repeat="daily", zone="UTC")}}
        lighting = SimpleNamespace(run_scene=AsyncMock(return_value={"a": {"power": "accepted"}}))
        await tick(datetime.fromisoformat("2025-12-25T18:30:00+00:00"), asyncio.Lock(),
                   AsyncMock(return_value=state), AsyncMock(side_effect=state.update),
                   SimpleNamespace(task=None), lighting)
        lighting.run_scene.assert_awaited_once_with("x", "hall")
        self.assertEqual(state["calendar"]["a"]["result"], "sent")


class MatterTest(unittest.IsolatedAsyncioTestCase):
    async def test_allowlist_and_capabilities(self):
        request = AsyncMock(return_value=json.dumps([
            dict(id="switch.star", state="on"), dict(id="light.tree", state="off", modes=["xy"], brightness=255)]))
        matter = Matter("switch.star, light.tree, switch.missing, lock.door", request)
        self.assertNotIn("lock.door", matter.entities)
        with self.assertRaises(ValueError):
            await matter.control("switch.other", "power", True)
        request.assert_not_called()
        for key, action in [("switch.missing", "power"), ("switch.star", "brightness")]:
            with self.assertRaises(ValueError):
                await matter.control(key, action, 50)
        self.assertTrue(all(call.args[0] == "template" for call in request.await_args_list))
        await matter.control("light.tree", "color", [5, 10, 15])
        request.assert_awaited_with("services/light/turn_on", {"entity_id": "light.tree", "rgb_color": [5, 10, 15]})
        await matter.control("switch.star", "power", False)
        request.assert_awaited_with("services/switch/turn_off", {"entity_id": "switch.star"})

    async def test_master_skips_plugs(self):
        lights = Lighting(SimpleNamespace(), None, None, None)
        lights.command_lights = AsyncMock(return_value={"lamp": {}, "plug": {"outlet": True}})
        lights.send = AsyncMock(return_value="accepted")
        await lights.control(SimpleNamespace(json=AsyncMock(return_value=dict(provider="all", action="power", value=True))))
        lights.send.assert_awaited_once_with("lamp", {}, "power", True)
