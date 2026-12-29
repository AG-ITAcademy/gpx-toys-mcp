# GPX Toys for Postman

[Open the public workspace](https://www.postman.com/gpxtoys-2882936/gpx-toys-api-and-mcp) · [REST](https://www.postman.com/gpxtoys-2882936/gpx-toys-api-and-mcp/collection/k2ubuhr/gpx-toys-race-hike-and-create-rest) · [MCP over HTTP](https://www.postman.com/gpxtoys-2882936/gpx-toys-api-and-mcp/collection/2hid4id/gpx-toys-race-hike-and-create-mcp-over-http) · [Native MCP](https://www.postman.com/gpxtoys-2882936/gpx-toys-api-and-mcp/collection/sgpmwsi/gpx-toys-mcp)

[<img src="https://run.pstmn.io/button.svg" alt="Run In Postman" style="width: 128px; height: 32px;">](https://god.gw.postman.com/run-collection/61098805-33a534b5-6fe8-45e9-8985-198308ff45ab?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D61098805-33a534b5-6fe8-45e9-8985-198308ff45ab%26entityType%3Dcollection%26workspaceId%3Da8ab48f8-9c18-4e88-84e7-3e8f0add1682)

**Try a race, a hike or a creative export.** Download [the REST collection](gpx-toys-journeys.postman_collection.json) or [the MCP over HTTP collection](gpx-toys-mcp.postman_collection.json). Both run the same three workflows. No GPX Toys account, API key or personal file is needed.

1. Choose **Download raw file** on GitHub, then **Import** the JSON into a private Postman workspace. Select **No environment**.
2. Open one folder and choose **Run**. Use one manual iteration in the original order. Keep the names and scripts intact. The scripts assemble requests and pass results between steps.
3. Review the tests and responses. Three optional lookups skip by default. To preview the sample artwork, send request **3.1** on its own and open **Visualize**. [Save files](#save-files) when the checks pass.

| Folder | What the fictional Juniper Loop run produces |
| --- | --- |
| Race organizer | A 7.05 km course, 325.78 m longer with 30 m more climbing. Fox Meadow moved. Check the exported running FIT for Pine Spring (water) then Fox Meadow (aid station). Save the separate A4 PDF route card. |
| Hike planner | A walking estimate with climbing and breaks, nine UTC arrival times and daylight checks. Weather, satellite snow observations and phone evidence are optional. |
| Activity creator | A 1200 × 1500 poster, a four-second elevation profile MP4 and a four-second route MP4. Both videos are portrait and silent. |

The offshore demo is fictional. Never navigate it. Runs send inline data to GPX Toys. They create no public link and publish nothing. Postman, clients and run histories may retain data. Check [privacy](https://gpx.toys/privacy) and [terms](https://gpx.toys/terms) before using personal files.

## Browse the MCP tools

Use the [native Postman collection](postman/collections/GPX%20Toys%20MCP) in local mode or [create an MCP request](https://learning.postman.com/docs/use/send-requests/protocols/mcp-requests/create) with **HTTP**, `https://gpx.toys/mcp` and **No Auth**. Use **Auto** under **Settings → MCP protocol version**. Legacy is also supported. Both modes discover 59 tools and one interactive map resource. Display support depends on the client. Click **Load capabilities → Tools** and run `gpx_guide` with `{"language":"en","topic":"reduce"}`. For a two-point example see [Connect to GPX Toys](postman/collections/GPX%20Toys%20MCP/Connect%20to%20GPX%20Toys.request.yaml).

With [Postman CLI](https://learning.postman.com/docs/postman-cli/postman-cli-installation) installed, run this from the directory containing this guide.

```sh
postman mcp inspect --request "postman/collections/GPX Toys MCP/Connect to GPX Toys.request.yaml" --no-login --json
```

The native collection uses Postman's tool browser. The two portable v2.1 collections run as ordered HTTP requests. The MCP runner calls tools directly using stateless JSON-RPC.

## Save files

Save a complete **response JSON** for one step. The [Python helper](unpack.py) works offline with Python 3.10+ and refuses to replace existing files.

```sh
python unpack.py fit.json course.fit
python unpack.py card.json course.pdf
python unpack.py poster.json poster.png
python unpack.py profile.json profile.mp4
python unpack.py route.json route.mp4
```

For reliable access to all full responses, [Newman](https://learning.postman.com/docs/collections/using-newman-cli/command-line-integration-with-newman/) can run either portable collection locally. In an empty private folder with your collection and the helper, run one example.

```sh
newman run gpx-toys-mcp.postman_collection.json --folder "Race organizer" -r cli,json --reporter-json-export race.json
python unpack.py race.json course.fit --step 1.4
python unpack.py race.json course.pdf --step 1.7
```

For **Activity creator**, use that folder name and a fresh report filename. Steps **3.1**, **3.2** and **3.3** contain the PNG, profile MP4 and route MP4 respectively. Keep the report private. It contains complete requests and responses, including route data. Remove it when finished.

## Plan your own trip

Only send data you have permission to share. Review sensor readings, exact locations, times and titles. For a route that must stay on the device, use the [local browser tools](https://gpx.toys/). Keep personal data out of public collections, examples and repositories.

Supply **one local JSON data row** to your runner. In Newman, add `-d inputs.json`. Leave the sample variables untouched. This example adjusts pace only.

```json
[{"walkKmh":4.5,"climbMinutes":10,"stopMinutes":20}]
```

- **Course** — Add `gpx` as a JSON string containing the actual GPX XML. Set `approveGpxToys` to boolean `true` after reviewing it. A race comparison also needs `previousGpx`. Use a JSON encoder to escape quotes and line breaks.
- **Race** — Use `aidStations` for an ordered array of 1–64 unique names. Otherwise all prior waypoint names are expected. Selected stops must be within 100 m of the route. Keep `title` and stop names within 31 UTF-8 bytes for FIT. `runKmh` defaults to 9 if usable timestamps are absent. Review movement, geometry, off-course stops and the actual device file with the organizer before release. The comparison summarizes endpoints and totals. The PDF contains an outline, profile and statistics. It does not list aid stations.
- **Hike** — Set `startUtc` to a future ISO timestamp ending in `Z`. The default rounds up to the hour at least an hour ahead. The estimate uses 4 km/h plus 10 minutes per 100 m climbed and 15 minutes of stops. Daylight assumes even progress and excludes terrain shadows.
- **Art** — Use a public `title` of up to 65 characters and a route with elevations. Check the visible track before sharing.

### Optional provider lookups

Each permission is a separate JSON boolean. Omission, `false` and string values leave it off. Only enable the providers you approve.

| Set to true | What GPX Toys requests |
| --- | --- |
| `weather` | MET Norway forecast at estimated arrivals. Uses rounded locations and elevations. Finish within the next ten days. |
| `snow` | NASA satellite tiles for recent observed ground snow. Check dates. Clouds and missing pixels mean unknown. |
| `mobile` | Historical RTR-NetTest results near the route using coarse search bounds. The filter radius is 1 km. |
| `mobile` and `predictions4g` | If nearby tests are absent, enable regional outdoor 4G estimates using map bounds from Germany's BNetzA or Switzerland's OFCOM where available. |

Missing tests leave reception unknown. Forecasts, observations and predictions cannot establish trail safety or guarantee emergency calling. Review source dates, warnings and attribution in each response.

[GPX Toys API](https://gpx.toys/gpx-api) · [MCP guide](https://gpx.toys/gpx-mcp-server) · [Other automations](../README.md)
