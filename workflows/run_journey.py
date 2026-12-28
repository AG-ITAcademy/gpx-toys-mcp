#!/usr/bin/env python3
"""Run the three GPX Toys workflows via public MCP. Python 3.10+, no dependencies."""
import argparse
import base64
from datetime import datetime
from hashlib import sha256
from html import escape
import http.client
from itertools import count
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "antigravity" / "assets"
VERSION = "2025-11-25"
DEMO = {
    "juniper-loop.gpx": "f904b96504bf6daada43d43851c0071f57d7b32689c884df155946e199bdbb2c",
    "juniper-loop-previous.gpx": "575814b224215ca8ace67297d25617c1befad6679513cc09663207c647bc8449",
}


class ToolError(Exception):
    """Fixed messages only. Keep the route and responses out of terminal logs."""


class Connector:
    def __init__(self):
        self.ids = count(1)
        hello = self.rpc("initialize", {"protocolVersion": VERSION, "capabilities": {},
                         "clientInfo": {"name": "GPX Toys journeys", "version": "1.0"}})
        if hello.get("protocolVersion") != VERSION or hello["serverInfo"]["name"] != "gpx-toys":
            raise ToolError("Unexpected MCP endpoint or version.")
        self.rpc("notifications/initialized", {}, notify=True)

    def rpc(self, method, params, notify=False):
        msg = {"jsonrpc": "2.0", "method": method, "params": params}
        if not notify:
            msg["id"] = next(self.ids)
        headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
                   "User-Agent": "GPXToys-Journeys/1.0", "DNT": "1", "Sec-GPC": "1"}
        if method != "initialize":
            headers["MCP-Protocol-Version"] = VERSION
        body = json.dumps(msg, ensure_ascii=False, separators=(",", ":")).encode()
        if len(body) > 1_048_576:
            raise ToolError("Request over 1 MiB. Simplify a local copy first.")
        conn = http.client.HTTPSConnection("gpx.toys", timeout=60)
        try:
            conn.request("POST", "/mcp", body, headers)
            resp = conn.getresponse()
            if resp.status != (202 if notify else 200):
                raise ToolError(f"HTTP {resp.status}. Check the input size or try later.")
            if notify:
                return
            raw = resp.read(4_194_305)
            if len(raw) > 4_194_304 or resp.headers.get_content_type() != "application/json":
                raise ToolError("Unexpected or oversized MCP reply.")
        finally:
            conn.close()
        data = json.loads(raw)
        if data.get("id") != msg["id"] or data.get("jsonrpc") != "2.0" or "result" not in data:
            raise ToolError("MCP request rejected.")
        return data["result"]

    def __call__(self, tool, **args):
        reply = self.rpc("tools/call", {"name": "gpx_" + tool, "arguments": args})
        if reply.get("isError") or "structuredContent" not in reply:
            raise ToolError(f"{tool} did not return a result. Check the route and options.")
        return reply["structuredContent"]


def read_route(path, demo=False):
    if path.suffix.lower() != ".gpx" or not path.is_file() or path.stat().st_size > 1_048_576:
        raise ToolError("Choose a local .gpx file smaller than 1 MiB.")
    xml = path.read_text(encoding="utf-8-sig")
    if demo and sha256(xml.encode()).hexdigest() != DEMO.get(path.name):
        raise ToolError("Demo file has changed. Restore the original or explicitly select your own GPX.")
    if "<!DOCTYPE" in xml or "<!ENTITY" in xml or ET.fromstring(xml).tag.split("}")[-1] != "gpx":
        raise ToolError("Expected GPX XML without custom entities.")
    return xml


def decode(result, kind):
    f = result["file"]
    b = base64.b64decode(f["base64"], validate=True)
    valid = {"fit": b[8:12] == b".FIT" and len(b) > 14 and len(b) == b[0] + int.from_bytes(b[4:8], "little") + 2,
             "png": b.startswith(b"\x89PNG\r\n\x1a\n") and b.endswith(b"IEND\xaeB\x60\x82"),
             "pdf": b.startswith(b"%PDF-") and b.rstrip().endswith(b"%%EOF"),
             "mp4": b[4:8] == b"ftyp" and b"moov" in b and b"mdat" in b}
    if not valid[kind]:
        raise ToolError(f"Incomplete or unexpected {kind} file.")
    return b


def plain(value):
    return escape(str(value), quote=True)


def page(title, category, intro, headings, rows, notes, demo=False):
    """Generate an offline, printable brief. No remote resources or active content."""
    def cells(tag, items):
        return "<tr>" + "".join(f"<{tag}>{plain(v)}</{tag}>" for v in items) + "</tr>"
    header = cells("th", headings)
    body = "".join(cells("td", row) for row in rows)
    details = "".join(f"<p>{plain(s)}</p>" for s in notes)
    label = "Fictional example · Do not navigate" if demo else "Draft · Review before sharing"
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>{plain(title)} | GPX Toys</title>
<style>
*{{box-sizing:border-box}}body{{margin:6vh auto;padding:0 5%;max-width:1060px;font:16px/1.5 system-ui;color:#162e39}}
header{{display:flex;justify-content:space-between;align-items:center;gap:12px;border-top:4px solid #fc603b;padding-top:16px}}
b{{color:#006b63}}small{{text-align:right}}h1{{font-size:clamp(30px,5vw,56px);line-height:1.04;letter-spacing:-.04em;margin:28px 0 12px;overflow-wrap:anywhere}}
h2{{font-size:17px;line-height:1.6;font-weight:500;margin:0 0 24px}}section{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}}
th,td{{padding:11px 9px;border-bottom:1px solid #dfe7ea;text-align:left}}th{{background:#edf6f1;color:#00584f}}
p{{font-size:14px;color:#425969;margin:10px 0}}footer{{border-top:1px solid #dfe7ea;margin-top:24px;padding-top:9px}}
@media print{{body{{margin:0;padding:0}}section{{overflow:visible}}td,th{{font-size:11px;padding:6px}}tr{{break-inside:avoid}}}}
</style><header><b>GPX Toys &nbsp; / &nbsp; {plain(category)}</b><small>{label}</small></header>
<h1>{plain(title)}</h1><h2>{plain(intro)}</h2><section><table><thead>{header}</thead><tbody>{body}</tbody></table></section>
<footer>{details}</footer></html>""".encode()


def number(n, unit="", spec=".0f"):
    return "Unknown" if n is None else format(n, spec) + unit


def race(call, route, old, a):
    report = call("compare", gpx=route, reference_gpx=old)["report"]
    def stops(gpx):
        info = call("waypoints", gpx=gpx, action="list")["report"]
        if info.get("omitted"):
            raise ToolError("The waypoint list was truncated. Reduce the file and retry.")
        return info["waypoints"]
    before, after = stops(old), stops(route)
    chosen = a.stops if a.gpx else ["0:water", "1:aid_station"]
    points, expected = [], []
    for value in chosen:
        index, _, typ = value.partition(":")
        if not index.isdecimal() or int(index) >= len(after):
            raise ToolError("Use zero-based waypoint numbers present in the new GPX.")
        entry = after[int(index)]
        name = entry["name"]
        if not name or sum(w["name"] == name for w in after) != 1 or name in expected or len(name.encode()) > 31:
            raise ToolError("Select distinct named stops of at most 31 UTF-8 bytes.")
        points.append({"waypoint_index": int(index), "type": typ or "aid_station"})
        expected.append(name)
    fit = call("to_fit", gpx=route, name=a.title, sport="running", speed_kmh=a.speed, course_points=points)
    payload = decode(fit, "fit")
    returned = call("fit_to_gpx", data_base64=fit["file"]["base64"])["gpx"]
    converted = ET.fromstring(returned)
    actual = [p.findtext("{*}name") for p in converted.findall("{*}wpt")]
    if actual != expected or len(converted.findall(".//{*}trkpt")) != report["track"]["points"]:
        raise ToolError("FIT check failed. Verify the stop names, their order along the course and track points.")
    rows = []
    for point in (after[i["waypoint_index"]] for i in points):
        matches = [p for p in before if p["name"] == point["name"]]
        change = "New name" if not matches else "Check duplicate old names" if len(matches) > 1 else (
            "Location changed" if any(matches[0][k] != point[k] for k in ("lat", "lon")) else "Same location")
        rows.append([point["name"], change, "Verified"])
    stats, diff = report["track"], report["difference"]
    intro = (f'{stats["distance_m"]/1000:.2f} km ({diff["distance_m"]:+.0f} m) · '
             f'Ascent {number(stats["ascent_m"], " m")} ({number(diff["ascent_m"], " m", "+.0f")})')
    notes = [f'Start shifted {report["start_separation_m"]:.0f} m. Finish shifted {report["finish_separation_m"]:.0f} m.',
             "Stops are listed in course order. Check the route and station locations with the organizer."]
    omitted = [p["name"] for p in before if p["name"] and p["name"] not in expected]
    if omitted:
        notes.append("Earlier names absent from the selected stops · " + ", ".join(omitted))
    notes.extend(fit.get("warnings", []))
    card = decode(call("pdf", gpx=route, title=a.title), "pdf")
    return {"course.fit": payload, "route-card.pdf": card,
            "changes.html": page(a.title, "Course update", intro, ["Stop", "Compared with previous GPX", "FIT name"],
                                 rows, notes, not a.gpx)}


def hike(call, route, a):
    inputs = {"gpx": route, "duration_hours": a.hours, "start_time": a.start}
    daylight = call("daylight", **inputs)
    plan = daylight["report"]["departures"][0]
    plans = [plan]
    inputs["start_time"] = plan["start"]
    notes = []
    sources = {"daylight": daylight}
    if a.compare_start:
        other = call("daylight", **dict(inputs, start_time=a.compare_start))
        plans.append(other["report"]["departures"][0])
        sources["alternative_daylight"] = other
    for departure in plans:
        finish = departure["checkpoints"][-1]
        sunset = finish.get("sunset") or "unknown"
        notes.append(f'{departure["start"]} to {departure["finish"]} · '
                     f'{departure["dark_checkpoints"]} of {len(departure["checkpoints"])} in darkness · '
                     f'Sunset at finish {sunset}')
    notes.extend(daylight.get("warnings", []))
    def lookup(enabled, key, label, **data):
        if not enabled:
            notes.append(f"{label} · Not requested.")
            return {}
        try:
            result = call(key, **data, allow_external=True)
            report = result["report"]
        except (ToolError, OSError, http.client.HTTPException, ValueError, KeyError):
            notes.append(f"{label} · Unavailable. No conclusion can be drawn.")
            sources[key] = {"status": "unavailable"}
            return {}
        sources[key] = result
        notes.extend(result.get("warnings", []))
        return report
    if a.compare_start:
        weather = lookup(a.weather, "compare_departures", "Weather", gpx=route,
                         duration_hours=a.hours, start_times=[p["start"] for p in plans])
    else:
        weather = lookup(a.weather, "route_conditions", "Weather", **inputs, include_terrain=False)
    snow = lookup(a.snow, "snow_cover", "Snow observations", gpx=route)
    signal = lookup(a.signal, "mobile_coverage", "Mobile tests", gpx=route, include_predictions=a.predict_4g)
    wx = {(r["arrival"], r["distance_m"]): r
          for p in weather.get("departures", []) for r in p.get("checkpoints", [])}
    obs = {r["distance_m"]: r for r in snow.get("checkpoints", [])}
    labels = {"cloud": "Cloudy", "no_snow": "No snow detected", "snow": "Snow detected"}
    headers = ["km", "Arrival UTC", "Light"]
    if a.weather:
        headers.extend(["Temp.", "Wind", "Precip."])
    if a.snow:
        headers.append("Ground snow · UTC date")
    out = []
    for r in (row for p in plans for row in p["checkpoints"]):
        t = r["arrival"]
        rec = [f'{r["distance_m"]/1000:.2f}', t[:16].replace("T", " "), "Day" if r["daylight"] else "Dark"]
        if a.weather:
            w = wx.get((t, r["distance_m"]), {})
            rain = number(w.get("precipitation_mm"), " mm", ".1f")
            if w.get("window_hours") and w.get("precipitation_mm") is not None:
                rain += f' / {w["window_hours"]} h'
            rec.extend([number(w.get("temperature_c"), " °C", ".1f"), number(w.get("wind_kmh"), " km/h"), rain])
        if a.snow:
            sample = obs.get(r["distance_m"], {})
            status = labels.get(sample.get("status"), "Unknown")
            observation = status + (" · " + sample["date"] if sample.get("date") else "")
            if sample.get("cloud_date") and sample["cloud_date"] != sample.get("date"):
                observation += " · Cloudy " + sample["cloud_date"]
            rec.append(observation)
        out.append(rec)
    if weather:
        notes.append("Forecast · MET Norway · https://api.met.no/ · CC BY 4.0")
    if snow:
        notes.append("Observed ground snow · NASA GIBS VIIRS NOAA-20. Observations may predate the trip.")
    if signal:
        n = signal["tests"]
        evidence = (f'{n} nearby tests within {signal["radius_m"]} m' if n else "No nearby tests. Reception unknown.")
        if n and signal.get("by_network"):
            evidence += " · " + ", ".join(f"{count} {tech}" for tech, count in sorted(signal["by_network"].items()))
        notes.append("Mobile · " + evidence + " · RTR-NetTest Open Data, CC BY 4.0 · https://www.netztest.at/en/interface")
        for model in signal.get("predictions_4g", []):
            samples = model.get("checkpoints", [])
            known = sum(isinstance(c.get("predicted_networks"), int) for c in samples)
            summary = f"{known} of {len(samples)} samples have predictions" if samples else "Unavailable"
            notes.append(f'4G model · {model["country"]} · {summary} · {model["credit"]} · {model["source"]}')
    dark = " vs ".join(str(p["dark_checkpoints"]) for p in plans)
    info = f'{len(plan["checkpoints"])} checkpoints · {dark} in darkness · {a.hours:g} h planned'
    return {"hike.html": page(a.title, "Arrival plan", info, headers, out, dict.fromkeys(notes), not a.gpx),
            "details.json": json.dumps(sources, indent=2, ensure_ascii=False).encode()}


def story(call, route, a):
    profile = call("profile", gpx=route)["report"]
    stats = profile["summary"]
    if not stats.get("height_pairs") or profile["measured_points"] != stats["points"]:
        raise ToolError("A complete elevation profile is needed for the animation. Check the original track.")
    settings = {"gpx": route, "orientation": "portrait", "seconds": a.seconds}
    poster = call("poster", gpx=route, title=a.title, theme=a.theme)
    animation = call("animation", **settings)
    video = call("video", **settings, camera="overview")
    caption = f'{a.title}\n{stats["distance_m"]/1000:.2f} km · {number(stats["ascent_m"], " m")} ascent'
    if not a.gpx:
        caption += "\nFictional demo · Do not navigate"
    return {"poster.png": decode(poster, "png"), "profile.mp4": decode(animation, "mp4"),
            "route.mp4": decode(video, "mp4"), "caption.txt": (caption+"\n").encode()}


def parse_args(argv=None):
    cli = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    sub = cli.add_subparsers(dest="action", required=True)
    for action in ["race", "hike", "story"]:
        parser = sub.add_parser(action, allow_abbrev=False)
        parser.add_argument("--gpx", type=Path, help="Local GPX file. Omit for the fictional Juniper Loop.")
        parser.add_argument("--allow-upload", action="store_true", help="Send the named GPX files to gpx.toys.")
        parser.add_argument("--title", help="Short title to print on the results")
        parser.add_argument("--out", type=Path, help="New directory for local results")
        if action == "race":
            parser.add_argument("--previous", type=Path, help="Previous GPX for comparison")
            parser.add_argument("--stop", dest="stops", action="append", metavar="INDEX[:TYPE]",
                                help="Waypoint index starting at zero. Repeat in order along the course.")
            parser.add_argument("--speed", type=float, default=9, help="Planned running speed (km/h)")
        if action == "story":
            parser.add_argument("--theme", choices=["minimal", "vintage", "dark"], default="dark")
            parser.add_argument("--seconds", type=int, choices=range(2, 7), default=4)
        if action == "hike":
            parser.add_argument("--start", help="ISO departure with UTC offset. Real files default to the next UTC hour.")
            parser.add_argument("--compare-start", help="Optional second departure, paired with --start")
            parser.add_argument("--hours", type=float, default=2, help="Total trip time including breaks")
            parser.add_argument("--weather", action="store_true", help="Share rounded checkpoints and heights with MET Norway")
            parser.add_argument("--snow", action="store_true", help="Request nearby NASA satellite tiles")
            parser.add_argument("--signal", action="store_true", help="Query RTR-NetTest with regional bounds")
            parser.add_argument("--predict-4g", action="store_true", help="Also request BNetzA/OFCOM tiles if tests are missing")
    a = cli.parse_args(argv)
    if (a.gpx or getattr(a, "previous", None)) and not a.allow_upload:
        cli.error("Review location, sensor and timestamp data first. Use --allow-upload to send these files to GPX Toys.")
    if a.action == "race":
        if not 0.1 <= a.speed <= 250:
            cli.error("Speed must be between 0.1 and 250 km/h.")
        if not (bool(a.gpx) == bool(a.previous) == bool(a.stops)):
            cli.error("Supply --gpx, --previous and one or more --stop values together, or omit all three.")
        types = {"general", "water", "food", "aid_station", "first_aid", "summit", "danger"}
        if a.stops and (len(a.stops) > 64 or any(not v.partition(":")[0].isdecimal()
                                              or (":" in v and v.partition(":")[2] not in types) for v in a.stops)):
            cli.error("Use up to 64 waypoint indices with optional types like 0:water or 1:aid_station.")
    if a.action == "hike":
        if not 0.05 <= a.hours <= 216:
            cli.error("Choose a trip length between 0.05 and 216 hours.")
        if a.predict_4g and not a.signal:
            cli.error("--predict-4g also requires --signal.")
        if a.compare_start and not a.start:
            cli.error("Choose --start and --compare-start together.")
        if not a.gpx and not a.start and not (a.weather or a.snow or a.signal):
            a.start, a.compare_start = "2026-03-14T09:00:00Z", "2026-03-14T19:00:00Z"
        dates = []
        for value in (a.start, a.compare_start):
            if value is None:
                continue
            try:
                when = datetime.fromisoformat(value.replace("Z", "+00:00"))
                if not when.tzinfo:
                    raise ValueError
                dates.append(when)
            except ValueError:
                cli.error("Use a UTC offset or Z for each departure.")
        if len(dates) != len(set(dates)):
            cli.error("Choose two distinct departures.")
    a.title = a.title or ("My route" if a.gpx else "Juniper Loop")
    if len(a.title.encode()) > 31 or not a.title.isprintable() or not a.title.strip():
        cli.error("Use a printable title of at most 31 UTF-8 bytes.")
    if a.out is None:
        a.out = Path("gpx-" + a.action)
    if a.out.exists() or a.out.is_symlink() or not a.out.parent.is_dir():
        cli.error("Choose a new --out folder with an existing parent. Existing results will not be overwritten.")
    return a


def run(a, factory=Connector):
    route = read_route(a.gpx or ASSETS / "juniper-loop.gpx", not a.gpx)
    old = read_route(a.previous or ASSETS / "juniper-loop-previous.gpx", not a.previous) if a.action == "race" else None
    call = factory()
    if a.action == "race":
        files = race(call, route, old, a)
    elif a.action == "hike":
        files = hike(call, route, a)
    else:
        files = story(call, route, a)
    a.out.mkdir(mode=0o700)
    for name, payload in files.items():
        with (a.out / name).open("xb") as stream:
            stream.write(payload)
    return list(files)


if __name__ == "__main__":
    options = parse_args()
    try:
        artifacts = run(options)
    except ToolError as exc:
        raise SystemExit(str(exc)) from None
    except (OSError, ValueError, KeyError, TypeError, ET.ParseError, http.client.HTTPException):
        raise SystemExit("Check your files and network. No automatic retry was made.") from None
    print("Saved in", options.out, "·", ", ".join(artifacts))
    if not options.gpx:
        print("Fictional course. Do not use for navigation.")
