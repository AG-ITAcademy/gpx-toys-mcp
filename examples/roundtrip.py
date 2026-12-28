"""Make a fictional FIT course and verify both stops using GPX Toys MCP."""

import base64
import http.client
import json
import sys
import xml.etree.ElementTree as ET
from contextlib import closing
from pathlib import Path

VERSION = "2025-11-25"
USER_AGENT = "GPXToys-CourseDemo/1.0"
OUTPUT = Path("lantern-ridge.fit")

# Fictional coordinates and elevations for testing only. Do not navigate this route.
GPX = """<gpx version="1.1" creator="Course demo" xmlns="http://www.topografix.com/GPX/1/1">
  <wpt lat="0.102" lon="-30.096"><name>Blue Well</name></wpt>
  <wpt lat="0.103" lon="-30.089"><name>Kite Hill</name></wpt>
  <trk><name>Lantern Ridge</name><trkseg>
    <trkpt lat="0.100" lon="-30.100"><ele>120</ele></trkpt>
    <trkpt lat="0.102" lon="-30.096"><ele>140</ele></trkpt>
    <trkpt lat="0.101" lon="-30.092"><ele>135</ele></trkpt>
    <trkpt lat="0.103" lon="-30.089"><ele>180</ele></trkpt>
    <trkpt lat="0.105" lon="-30.085"><ele>150</ele></trkpt>
  </trkseg></trk>
</gpx>"""


def rpc(method, params, request_id=None):
    """Use the JSON response mode of this stateless Streamable HTTP endpoint."""
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if request_id is not None:
        message["id"] = request_id
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": USER_AGENT,
        "DNT": "1",
        "Sec-GPC": "1",
    }
    if method != "initialize":
        headers["MCP-Protocol-Version"] = VERSION

    # http.client never follows redirects. Only accept the expected success status.
    with closing(http.client.HTTPSConnection("gpx.toys", timeout=30)) as conn:
        conn.request("POST", "/mcp", json.dumps(message).encode(), headers)
        response = conn.getresponse()
        if response.status != (202 if request_id is None else 200):
            raise ValueError(f"{method} returned HTTP {response.status}")
        if request_id is None:
            return
        if response.headers.get_content_type() != "application/json":
            raise ValueError(f"{method} did not return JSON")
        body = response.read(4_194_305)
        if len(body) > 4_194_304:
            raise ValueError("Response exceeds 4 MiB")
    reply = json.loads(body)
    if reply["jsonrpc"] != "2.0" or reply["id"] != request_id:
        raise ValueError(f"Unexpected reply to {method}")
    if "error" in reply:
        raise ValueError(f"{method} failed with RPC code {reply['error']['code']!r}")
    return reply["result"]


def call(request_id, tool, **arguments):
    result = rpc("tools/call", {"name": tool, "arguments": arguments}, request_id)
    if result.get("isError"):
        raise ValueError(f"{tool} rejected the example")
    return result["structuredContent"]


def main():
    if OUTPUT.exists():
        raise FileExistsError
    hello = rpc("initialize", {
        "protocolVersion": VERSION,
        "capabilities": {},
        "clientInfo": {"name": "course-demo", "version": "1.0"},
    }, 1)
    if hello["protocolVersion"] != VERSION or hello["serverInfo"]["name"] != "gpx-toys":
        raise ValueError("Unexpected server or MCP version")
    rpc("notifications/initialized", {})
    names = {tool["name"] for tool in rpc("tools/list", {}, 2)["tools"]}
    print(f"GPX Toys advertised {len(names)} tools.")
    if not {"gpx_to_fit", "gpx_fit_to_gpx"} <= names:
        raise ValueError("FIT conversion tools are unavailable")

    course = call(3, "gpx_to_fit", gpx=GPX, name="Lantern Ridge", sport="hiking",
                  speed_kmh=4, course_points=[
                      {"waypoint_index": 0, "type": "water"},
                      {"waypoint_index": 1, "type": "summit"},
                  ])
    encoded = course["file"]["base64"]
    fit = base64.b64decode(encoded, validate=True)
    if fit[8:12] != b".FIT" or len(fit) != fit[0] + int.from_bytes(fit[4:8], "little") + 2:
        raise ValueError("Unexpected FIT header or size")
    recovered = call(4, "gpx_fit_to_gpx", data_base64=encoded)
    root = ET.fromstring(recovered["gpx"])
    stops = [pt.findtext("{*}name") for pt in root.findall("{*}wpt")]
    points = root.findall(".//{*}trkpt")
    if stops != ["Blue Well", "Kite Hill"] or len(points) != 5:
        raise ValueError("The track point count or stop order changed")
    print("Verified 5 track points and both stops in order: Blue Well -> Kite Hill.")
    with OUTPUT.open("xb") as destination:
        destination.write(fit)
    print(f"Saved {OUTPUT} ({len(fit)} bytes). Fictional course for testing only.")


if __name__ == "__main__":
    try:
        main()
    except FileExistsError:
        sys.exit(f"Keeping existing {OUTPUT}. Run again in a different folder.")
    except (OSError, http.client.HTTPException, ValueError, ET.ParseError) as error:
        sys.exit(f"Course demo failed: {error}")
    except (KeyError, TypeError, AttributeError, RecursionError):
        sys.exit("Course demo failed. Unexpected server response.")
