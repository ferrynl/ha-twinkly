"""Run with python scripts/check_mixer.py using Playwright and Chromium. All requests are mocked."""

from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1] / "twinkly"
lights = [
    dict(
        id=str(i),
        name=n,
        provider=b,
        status="online",
        state=dict(on=True, brightness=v, color=[255, 150, 50]),
        capabilities=dict(power=True, rgb=True, brightness=True),
    )
    for i, (n, b, v) in enumerate(
        [
            ("Kerstboom", "twinkly", 75),
            ("Leeslamp", "hue", 40),
            ("Ledstrip", "govee", 90),
        ]
    )
]
data = dict(
    lights=lights,
    groups=dict(g=dict(name="Woonkamer", members=["0", "1", "2"])),
    scenes={
        n: dict(name=n, color=c, group="g", on=True, brightness=65)
        for n, c in [
            ("Gouden uur", [255, 170, 60]),
            ("Poollicht", [75, 235, 195]),
            ("Avond", [145, 100, 255]),
        ]
    },
)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=shutil.which("chromium"))
    page = b.new_page()

    def respond(route):
        asset = ROOT / route.request.url.split("/")[-1]
        if asset.suffix in {".html", ".js", ".css"} and asset.is_file():
            route.fulfill(path=asset)
        else:
            route.fulfill(json=data if "lighting" in route.request.url else {})

    page.route("**/*", respond)
    page.goto("http://localhost/index.html")
    page.wait_for_selector(".mixer-fader", timeout=3000)
    for w in [1280, 390, 320]:
        page.set_viewport_size(dict(width=w, height=950))
        m = page.locator(".home-mixer")
        assert m.evaluate("(m)=>m.scrollWidth<=m.clientWidth")
        assert (
            len(
                set(
                    m.locator(".mixer-brand-faders input").evaluate_all(
                        "(items)=>items.map(i=>i.getBoundingClientRect().top)"
                    )
                )
            )
            == 1
        )
        assert "Woonkamer" in m.locator(".mixer-pad small").first.inner_text()
    m.locator('[data-mixer-key="target-1"]').click()
    master = m.locator(".mixer-center > .lighting-controls .mixer-fader")
    assert master.locator("output").inner_text() == "40%"
    master.locator("input").press("ArrowRight")
    assert master.locator("output").inner_text() == "41%"
