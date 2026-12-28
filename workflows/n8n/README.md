# GPX Toys workflows for n8n

Start with the included fictional Juniper Loop. Each workflow runs manually, uses built-in n8n nodes and calls the public [GPX Toys API](https://gpx.toys/api/v1/tools) over HTTPS. No API key, account with GPX Toys or community node is required.

| Workflow JSON | What you get |
| --- | --- |
| [Race organizer](race-organizer.json) | A draft course update, verified station names in a FIT course and a printable A4 route card |
| [Hiking planner](hiking-planner.json) | A nine-stop daylight briefing with optional weather, satellite snow observations and mobile coverage evidence |
| [Activity creator](activity-creator.json) | A portrait poster, two silent vertical videos and an editable caption |

## Try a sample

1. Download one JSON file. In a new n8n workflow, choose **⋯ → Import from File** and select it. See [n8n import instructions](https://docs.n8n.io/workflows/export-import/).
2. Choose **Execute workflow**. The first run works with the supplied sample. Leave the optional data sources off for the fictional route.
3. Open each green **Download** node, select **Binary** and download the file. If a **Hold** node ran, open its JSON output to see what needs attention.

**Before using a real route**, make a private copy and paste the GPX XML as fixed text in the first settings node. Remove sensitive locations and personal information first. Use only data you may send to your n8n host and GPX Toys. The workflow itself can retain pasted data, and workspace policies may retain execution history. Review [GPX Toys privacy](https://gpx.toys/privacy) and your host's settings. Never publish an edited workflow containing private routes. The templates do not post, email or publish results.

## Compare GPX race courses and verify aid stations in a FIT file

In **Choose race files**, replace the previous and revised GPX, title, revision and required station names. Enter one station per line in race order. List any water stops again in `water_stations`, or clear that field to mark all selected stops as aid stations. The revised file needs one exactly matching waypoint per name. Use 1–64 unique names within 100 m of the route. Keep the course and station names within 31 UTF-8 bytes each. The planned running speed defaults to 9 km/h if the original timestamps are unusable.

The [previous course](../../antigravity/assets/juniper-loop-previous.gpx) grows from 6.73 to 7.05 km in the [revision](../../antigravity/assets/juniper-loop.gpx), adding 325.78 m of distance and 30 m of ascent. The notice flags Fox Meadow's new location by comparing same-named waypoints. The workflow reads the generated FIT back and verifies that Pine Spring (water) precedes Fox Meadow (aid). Missing names, duplicates, incomplete waypoint lists, reordered stops or ambiguous passes stop the handoff. Invalid files or out-of-range points can stop the API step itself.

Review `update.txt`, `course.fit` and `card.pdf` before sending. Distance, climbing and endpoint changes can miss reroutes. Check the actual geometry, access to each station, FIT warnings and any sensor data on the intended device.

## Plan a hike with arrival weather, daylight, snow and mobile coverage

In **Plan hike**, set the GPX, trip title and hours including breaks. Enter a departure with an explicit UTC offset or `Z`. A blank departure uses the next UTC hour. The report assumes even pace and shows UTC plus the fixed offset you supplied. Account for any clock changes yourself.

All four switches start off. Enable each only if you agree to the corresponding lookup.

| Switch | What changes |
| --- | --- |
| `weather` | MET Norway receives rounded locations and elevations. Forecasts use the nearest available time step at each arrival. Plan to finish within ten days. |
| `snow` | NASA GIBS receives regional tile and date requests. VIIRS observations cover the past five UTC days, regardless of your departure date. Cloud and unknown readings are inconclusive. |
| `mobile` | RTR-NetTest receives a coarse search area. The report shows past measurements within 1 km. Missing tests leave reception unknown. |
| `predictions` | Requires `mobile` too. When no nearby tests match, rounded map bounds can go to BNetzA in Germany or OFCOM in Switzerland for outdoor 4G estimates. |

Save `hike.txt` and open **Trip evidence** for provider details and warnings. Skipped and unavailable sources remain labeled. Check current local information independently. Daylight excludes terrain shadows, satellite readings cannot establish trail safety and phone estimates cannot guarantee an emergency call.

## Turn a GPX track into a poster and two vertical videos

In **Choose activity**, paste a GPX with elevation, set a title, choose `minimal`, `vintage` or `dark` and set 2–6 seconds per clip. The sample uses four seconds. Check the distance and climb in `caption.txt` before sharing.

- `poster.png` is a 1200 × 1500 portrait poster.
- `profile.mp4` animates the elevation profile.
- `route.mp4` draws the route outline from above without a basemap.

Both silent MP4s measure 320 × 480. Missing elevations or a zero-length route can stop rendering. Correct the source track before running again.

## If a run stops

Check the first failed node and its inputs. Keep each API request within 10,000 points across all files and use compact GPX XML. The race workflow checks up to 300 waypoints per version. If a rate limit is reached, wait before running again. Optional hiking lookups may be unavailable even when daylight succeeds.
