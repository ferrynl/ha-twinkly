"""Minute-resolution calendar with durable, at-most-once local date claims."""
import asyncio
from datetime import date, datetime, time, timezone
import logging
import uuid
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from aiohttp import web

LOG = logging.getLogger(__name__)


def entry(body, shows, scenes):
    kind, target = body["kind"], body["target"]
    if kind not in ("show", "scene") or target not in (shows if kind == "show" else scenes):
        raise ValueError("Unknown target")
    day = date.fromisoformat(body["date"])
    clock = time.fromisoformat(body["time"])
    zone = body["zone"]
    if not isinstance(zone, str) or not 1 <= len(zone) <= 64:
        raise ValueError("Invalid zone")
    try:
        ZoneInfo(zone)
    except ZoneInfoNotFoundError as error:
        raise ValueError("Unknown zone") from error
    if (clock.strftime("%H:%M") != body["time"] or day.isoformat() != body["date"]
            or body["repeat"] not in ("once", "daily", "yearly")):
        raise ValueError("Invalid recurrence")
    result = {key: body[key] for key in ("kind", "target", "date", "time", "repeat", "zone")}
    if kind == "scene":
        result["group"] = scenes[target]["group"]
    return result


def due(row, now):
    local = now.astimezone(ZoneInfo(row["zone"]))
    day = local.date().isoformat()
    first = row["date"]
    if day < first or day == row.get("last") or local.strftime("%H:%M") != row["time"]:
        return None
    if day == first or row["repeat"] == "daily" or row["repeat"] == "yearly" and day[5:] == first[5:]:
        return day
    return None


async def tick(now, lock, load, save, playback, lighting):
    async with lock:
        data = await load()
        rows = data.get("calendar", {})
        pending = []
        for key, row in rows.items():
            try:
                day = due(row, now)
            except (KeyError, ValueError, TypeError):
                continue
            if day:
                pending.append((key, dict(row, last=day, result="pending")))
        if not pending:
            return
        await save({**data, "calendar": {**rows, **dict(pending)}})
    for key, row in pending:
        async with lock:
            data = await load()
            if key not in data["calendar"]:
                continue
        try:
            if playback.task is not None:
                result = "busy"
            elif row["kind"] == "show":
                playback.start(data["shows"][row["target"]])
                result = "started"
            else:
                outcomes = await lighting.run_scene(row["target"], row["group"])
                values = {v for actions in outcomes.values() for v in actions.values()}
                result = "sent" if values == {"accepted"} else "partial" if values & {"accepted", "unconfirmed"} else "failed"
        except (KeyError, TypeError, ValueError, OSError, RuntimeError, web.HTTPException):
            result = "failed"
        async with lock:
            data = await load()
            if key in data["calendar"]:
                await save({**data, "calendar": {**data["calendar"], key: dict(row, result=result)}})


def install_calendar(app, lock, load, save, playback, lighting, path):
    async def calendar(_app):
        async def run():
            while not path.exists():
                await asyncio.sleep(10)
            while True:
                try:
                    await tick(datetime.now(timezone.utc), lock, load, save, playback, lighting)
                except Exception:
                    LOG.exception("Calendar check failed")
                await asyncio.sleep(10)

        task = asyncio.create_task(run())
        try:
            yield
        finally:
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)

    app.cleanup_ctx.append(calendar)


def edit_calendar(data, body, lighting):
    rows = dict(data.get("calendar", {}))
    if body["action"] == "unschedule":
        del rows[body["id"]]
    else:
        row = entry(body, data["shows"], lighting.store.load_scenes())
        if len(rows) >= 100 or any(all(existing.get(k) == v for k, v in row.items()) for existing in rows.values()):
            raise web.HTTPConflict()
        rows[uuid.uuid4().hex] = row
    data["calendar"] = rows
