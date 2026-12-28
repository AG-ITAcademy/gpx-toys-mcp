# Do the water stop and summit survive a FIT export?

Run [roundtrip.py](roundtrip.py) with Python 3.10 or later and an internet connection. It needs only the standard library. The script contains a fictional hike, so you can try it without a GPS device, an account or a personal track.

From the repository root, run

```sh
python examples/roundtrip.py
```

Use `python3` on systems where that is your Python 3 command, or `py -3` on Windows. If you downloaded only the script, run `python roundtrip.py` in its folder.

### Expected result

```text
GPX Toys advertised 59 tools.
Verified 5 track points and both stops in order: Blue Well -> Kite Hill.
Saved lantern-ridge.fit (498 bytes). Fictional course for testing only.
```

The course appears in your working directory. The script refuses to overwrite an existing `lantern-ridge.fit`. You can inspect the file in a FIT reader. The planned hike uses 4 km/h and has two course points.

| Stop | FIT type | Distance from start |
| --- | --- | ---: |
| Blue Well | Water | 497.28 m |
| Kite Hill | Summit | 1,356.66 m |

These are invented places and elevations. Do not use this course for navigation. The tool count and file size may change with server updates.

### How the check works

The demo sends five HTTPS requests to `https://gpx.toys/mcp`. It reads no input files and requests no provider lookups or sharing.

1. `initialize`, `notifications/initialized` and `tools/list` establish the MCP version and find the conversion tools.
2. `gpx_to_fit` receives the GPX text and two explicitly selected stops. The zero-based `waypoint_index` counts GPX waypoints, so index 0 refers to Blue Well. Only selected stops become course points.
3. The script checks the decoded FIT header and size, then passes `file.base64` to `gpx_fit_to_gpx` as `data_base64`. It checks the recovered track point count and both waypoint names in order before saving the file.

To see why selecting the stops matters, remove the second `waypoint_index` entry in a copy of the script and run it in an empty folder. The check will flag the missing summit and leave the folder without a FIT file.

This example uses the JSON responses of the GPX Toys Streamable HTTP endpoint. For a chat client, follow the [connection guide](../clients/README.md).
