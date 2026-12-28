# GPX Toys automations

Choose [Google Antigravity](../antigravity/), [Postman](postman/), [n8n](n8n/) or the [terminal](#run-from-a-terminal). All three workflows include fictional inputs. The [smaller race example](#prepare-a-race-course-with-gpx-toys) also works with Make.

## Run from a terminal

Download or clone this repository. From its root, run any one command with Python 3.10 or later. [The runner](run_journey.py) uses the hosted GPX Toys MCP service over HTTPS. No extra dependencies or credentials are required.

```sh
python workflows/run_journey.py race
python workflows/run_journey.py hike
python workflows/run_journey.py story
```

| Folder | Expected result for the fictional [Juniper Loop](../antigravity/assets/juniper-loop.gpx) |
|---|---|
| `gpx-race` | Open `changes.html` to see the extra 326 m, 30 m of additional climbing and the relocated Fox Meadow stop. Check `course.fit` on your device and review `route-card.pdf`. |
| `gpx-hike` | Open `hike.html` to compare two fixed departures on 14 March 2026. Zero of nine morning checkpoints and four of nine evening checkpoints are dark. `details.json` holds the evidence. |
| `gpx-story` | Preview `poster.png`, `profile.mp4` and `route.mp4`. Edit `caption.txt` before sharing. Both clips are silent, four seconds long and 320 × 480. |

Results stay in a new local folder. To repeat a run, choose a fresh name with `--out second-run`. The built-in files are fictional and unsuitable for navigation. The samples make no third-party lookups.

### Use your own GPX

These commands send the selected documents to **gpx.toys**. Review all coordinates, timestamps, names and sensors first. Use only files you have permission to send. Keep outputs private, including the JSON evidence. No command posts results publicly.

```sh
python workflows/run_journey.py race --gpx revised.gpx --previous original.gpx --stop 0:water --stop 1:aid_station --title "Spring Run" --allow-upload --out race-review
python workflows/run_journey.py hike --gpx trek.gpx --hours 5 --allow-upload --out hiking-plan
python workflows/run_journey.py story --gpx ride.gpx --theme minimal --seconds 6 --allow-upload --out ride-art
```

- **Race** — Select up to 64 waypoint indices from the new GPX, starting at zero, in course order. Use distinct names up to 31 UTF-8 bytes. The runner verifies track point count and stop names in order after conversion. Check the course geometry separately. The planned running speed defaults to 9 km/h if times are unusable. Adjust with `--speed`.
- **Hike** — The default for your file is the next whole UTC hour. Use `--start` with an ISO timestamp including its UTC offset. Add `--compare-start` for a second departure. The report assumes even pace and shows UTC. Allow for terrain shadows and delays.
- **Story** — Use a track with complete elevations. Choose `minimal`, `dark` or `vintage` for the poster and 2–6 seconds for each clip.

### Optional hiking checks

Each flag opts into one additional lookup. Leave it out to skip that provider.

| Flag | Data shared through GPX Toys |
|---|---|
| `--weather` | Rounded checkpoint locations and elevations with MET Norway for arrival forecasts |
| `--snow` | Approximate map tiles with NASA GIBS to check recent ground observations |
| `--signal` | A regional search area with RTR-NetTest for historical phone tests |
| `--predict-4g` with `--signal` | Regional map bounds with BNetzA in Germany or OFCOM in Switzerland if no nearby tests are available |

Unrequested and unavailable lookups are labeled. Cloud can hide snow. Observations may predate the trip. Historical tests and predictions cannot establish current reception or emergency access. Always check local conditions.

## Prepare a race course with GPX Toys

Pick a template and try the fictional **Juniper Loop**. One GPX file supplies the track, a water stop called Pine Spring and an aid station called Fox Meadow. You can measure the route, load the stops into a FIT course and turn the outline into a printable poster.

| Choose your tool | Download the JSON | What you get |
|---|---|---|
| [Postman](#postman) | [REST collection](gpx-toys.postman_collection.json) | Ten checks, including a FIT round trip and a poster preview |
| [n8n](#n8n) | [Manual workflow](gpx-toys.n8n.json) | Two binary downloads from one run |
| [Make](#make) | [Scenario blueprint](gpx-toys.make.json) | Distance, ascent, file names and bytes for a later step |

Save the **raw JSON** for your tool. On GitHub, open the file and choose **Download raw file**. No GPX Toys account or API key is needed. Your platform may require an account or charge for runs.

**Run the example unchanged first.** It sends invented coordinates over HTTPS to the [GPX Toys REST API](https://gpx.toys/gpx-api). It reads no files from your device, contacts no map or weather providers and publishes nothing. Your workspace may retain inputs and results. Do not use the example for navigation.

## What to check

| Result | Juniper Loop |
|---|---|
| Course | 14 track points in one segment, 7.05 km, 140 m up and 140 m down |
| FIT | Running course with Pine Spring at 1.77 km and Fox Meadow at 5.31 km |
| Poster | 1200 × 1500 PNG with the loop in orange on a cream background |

The sample has no timestamps. The analysis reports a null duration and FIT export uses a planned speed of 9 km/h. Read the FIT warnings about planned times and selected stops. The poster shows the route and totals. Check the named stops in the FIT before using it on a device.

## Postman

1. In a private Postman desktop workspace, [import](https://learning.postman.com/docs/getting-started/importing-and-exporting/importing-data/) [the collection](gpx-toys.postman_collection.json). Select no environment.
2. Open **GPX Toys | Check a race course and its aid stations**. In the [Collection Runner](https://learning.postman.com/docs/tests-and-scripts/running-collections/intro-to-collection-runs/configure-collection-run/), keep all four requests in order and run one iteration. Expect ten passing assertions.
3. Request 2 exports the FIT. Request 3 reads it back and checks the point count and both waypoint names in order. The FIT exists in a run variable, so run these two together.
4. To preview the artwork, open request 4, choose **Send**, then [**Visualize**](https://learning.postman.com/docs/use/send-requests/response-data/visualizer/). To keep the files, save the JSON from requests 2 and 4 separately and [decode them locally](#save-a-file-from-json).

For a quick experiment, remove the second entry in `course_points` in a copy of request 2. Run the collection again. The stop check should flag the missing aid station even though the FIT export succeeded.

## n8n

1. Create a blank workflow. In the canvas menu, choose [**Import JSON**](https://docs.n8n.io/workflows/export-import/) or **Import from File** and select [the workflow](gpx-toys.n8n.json).
2. Review **Choose a course** and click **Execute workflow**. The workflow starts manually. It uses built-in nodes and needs no credentials.
3. Open **Measure course** and check `summary`. Inspect the warnings in **Export FIT**. Open **Download FIT** and **Download PNG** in turn. In each output panel, select **Binary** and download `course.fit` or `poster.png`.

The two branches use [Convert to File](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.converttofile/) to decode `file.base64`. If a node is unavailable, check support for HTTP Request 4.4 and Convert to File 1.2. If a browser blocks a download, use the JSON from **Export FIT** or **Render poster** with the helper below.

## Make

1. Create a new, empty scenario. Open the scenario menu and choose [**Import blueprint**](https://help.make.com/blueprints). Select [the blueprint](gpx-toys.make.json) and save. Leave scheduling off.
2. Review the GPX and title in module 1. Each [HTTP v4](https://apps.make.com/http) module uses **No authentication** and parses JSON. Choose **Run once**.
3. Inspect module 2 for the summary, module 3 for FIT warnings and module 4 for the PNG. Open **Collect stats and files** to see `distanceM`, `ascentM`, `fitName`, `fitBytes`, `posterName` and `posterBytes`.
4. For a later file step, map the matching name and bytes into its file name and data fields. Nothing is sent onward by this blueprint. To keep the files locally, download the **output bundles** of HTTP modules 3 and 4 separately and use the helper below.

The blueprint uses [escapeJSON and toBinary](https://help.make.com/text-and-binary-functions) for quotes, line breaks and binary files. The mapped requests and resulting files were checked against the live API. Import and execution inside a signed-in Make scenario remain unverified.

## Save a file from JSON

Save the complete JSON from one FIT or poster request as `response.json` in an empty folder. Put [save_result.py](save_result.py) beside it and run this command in that folder with Python 3.10 or later.

```sh
python save_result.py response.json
```

The helper works offline. It accepts a direct API reply or a single Make HTTP output bundle and writes `course.fit` or `poster.png`. It refuses to overwrite an existing file. Use the complete response, including the `file` object. Copying a truncated base64 preview can corrupt the file.

## Use another course

1. Work in a private copy. Choose a GPX file you have permission to send to **both** your automation platform and GPX Toys. Review coordinates, times, names, extensions and sensor readings. Check workspace sync, run history and [Make data settings](https://help.make.com/scenario-settings) before pasting. Keep sensitive originals on your device.
2. Paste the GPX XML and title into Postman collection variables `courseXml` and `courseTitle`, n8n **Choose a course**, or Make module 1. Use plain text, without a file path or a link. Update the sample-specific Postman assertions when changing the route.
3. In the FIT request, select your stops explicitly. `waypoint_index` starts at zero and refers to GPX waypoints. The example uses the first two, each named and within 100 m of the path. For a track without waypoints use `"course_points": []` or an entry such as `{"index":3,"name":"Water","type":"water"}` for the fourth track point. Check the sport and planned speed.
4. Review the result locally before sharing or transferring it. For another poster style, change `theme` to `minimal` or `dark`.

The [OpenAPI document](https://gpx.toys/gpx-openapi.json) describes the request fields. Keep each JSON request under 1 MiB including escaping, with at most 10,000 points across inputs. Responses are limited to 4 MiB. On HTTP 422 check the GPX and stop indices. On 429 or 503 wait for `Retry-After` before retrying. The service allows 30 POSTs per minute per IP, which other users of a hosted platform may share.

[GPX Toys privacy](https://gpx.toys/privacy) · [Terms](https://gpx.toys/terms) · [Try the Python MCP example](../examples/README.md)
