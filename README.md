# GPX Toys MCP

**What will the route be like when I get there?** Give an AI assistant a course and a departure time. Compare the weather as you reach different sections, look for snow in satellite observations, and see where a phone signal has actually been measured.

GPX Toys is a hosted [Model Context Protocol](https://modelcontextprotocol.io/) server for hiking, running, cycling and event planning. It also turns tracks into FIT courses with named stops, shareable maps, posters and short silent MP4 flyovers.

[Connect an assistant](https://gpx.toys/gpx-mcp-server) · [Client setup](clients/README.md) · [Run the FIT example](examples/README.md) · [Automation examples](workflows/README.md) · [Try the web tools](https://gpx.toys/)

[<img src="https://run.pstmn.io/button.svg" alt="Run In Postman" style="width: 128px; height: 32px;">](https://god.gw.postman.com/run-collection/61098805-33a534b5-6fe8-45e9-8985-198308ff45ab?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D61098805-33a534b5-6fe8-45e9-8985-198308ff45ab%26entityType%3Dcollection%26workspaceId%3Da8ab48f8-9c18-4e88-84e7-3e8f0add1682)

Try a fictional race course in the REST collection or [browse all 59 tools in Postman](https://www.postman.com/gpxtoys-2882936/gpx-toys-api-and-mcp/collection/sgpmwsi/gpx-toys-mcp). For native MCP discovery, leave **Settings → MCP protocol version** on **Auto**. Legacy also works.

## Explore a route in chat

Clients with MCP Apps support can show a map and elevation profile inside the conversation. Compare two courses, inspect a point on the climb, or explore daylight, weather, satellite snow and nearby mobile measurements. Each external lookup needs permission. In other clients, use the structured results and files directly.

![Juniper Loop course comparison with distance, climbing and profile](examples/demos/course-comparison.png)

The fictional [revised course](skills/gpx-race-organizer/assets/juniper-loop.gpx) adds **326 m** and **30 m of ascent** over the [previous version](skills/gpx-race-organizer/assets/juniper-loop-previous.gpx). Ask for a comparison with `gpx_compare`, then use `gpx_waypoints` to check the new location of Fox Meadow. [Download the sample FIT course](examples/demos/juniper-loop.fit).

![Silent Monte Luma flyover preview](examples/demos/flyover-preview.gif)

[Download the silent MP4](examples/demos/flyover.mp4) · [See the poster](examples/demos/race-poster.png) · [Try the fictional tracks](examples/demos/README.md)

## Connect

| Setting | Value |
|---|---|
| Server URL | `https://gpx.toys/mcp` |
| Transport | Streamable HTTP |
| Authentication | None |
| Registry name | `toys.gpx/gpx-toys` |

Add the URL to a client that supports remote MCP. No installation on your machine, API key or GPX Toys account is required. The endpoint accepts MCP POST requests. To browse the commands in a web browser, open the [reference](https://gpx.toys/gpx-mcp-server).

[Review in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522gpx-toys%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fgpx.toys%252Fmcp%2522%257D) · [Codex](clients/README.md#codex) · [Claude Code](clients/README.md#claude-code) · [Cursor](clients/README.md#cursor)

Try this first, without a personal route.

> Use GPX Toys to get the guide to reducing a GPX file below a device limit. Show me the sample file and the steps.

Look for a call to `gpx_guide` with `{"language":"en","topic":"reduce"}`. The catalog and guides are available in English, German, French, Spanish, Italian and Romanian. Use `gpx_catalog` to find the corresponding web tools.

## Install a GPX skill

On ClawHub, review [Hiking planner](https://clawhub.ai/ag-itacademy/skills/gpx-hiking-planner), [Race organizer](https://clawhub.ai/ag-itacademy/skills/gpx-race-organizer) or [Activity creator](https://clawhub.ai/ag-itacademy/skills/gpx-activity-creator). You can also install from the repository.

Connect the MCP server first. Review the instructions and choose one command in a terminal with Node.js. Select your assistant and installation scope when prompted. Keep tool approvals on.

| Skill and examples in six languages | Install |
|---|---|
| [Compare race revisions and check FIT stops](skills/gpx-race-organizer/examples.md) | `npx skills add AG-ITAcademy/gpx-toys-mcp --skill gpx-race-organizer` |
| [Compare hiking departures and daylight](skills/gpx-hiking-planner/examples.md) | `npx skills add AG-ITAcademy/gpx-toys-mcp --skill gpx-hiking-planner` |
| [Create a poster and two vertical clips](skills/gpx-activity-creator/examples.md) | `npx skills add AG-ITAcademy/gpx-toys-mcp --skill gpx-activity-creator` |

Each folder includes its own fictional Juniper Loop data and MIT-0 license. These instructions need a connected MCP client. They contain no scripts, service credentials or server implementation. If the Cursor plugin already provides these skills, skip the separate install.

## Run a complete workflow

| Start with | What you get |
|---|---|
| Two race course revisions | A change summary, a FIT course with checked aid stations and a printable PDF |
| A hike and a departure time | Daylight along the route, plus optional arrival weather, observed ground snow and mobile measurements |
| A recorded activity with elevation | A poster, two short portrait MP4s and a caption |

Try the fictional Juniper Loop with [Google Antigravity](antigravity/), [Postman](workflows/postman/), [n8n](workflows/n8n/) or [Python](workflows/README.md#run-from-a-terminal). The samples need no personal tracks. Review all outputs before sharing.

## Three useful workflows

[Try two fictional GPX files](examples/demos/README.md) with prompts in six languages. Compare start times, investigate a marathon recording or download a sample flyover and race poster.

| Goal | Tools to try | What to check |
|---|---|---|
| Pick a departure time | `gpx_compare_departures`, `gpx_route_conditions`, `gpx_daylight` | Compare estimated arrival times and weather along the route. An early start can mean very different conditions at the summit. |
| Check a section before a hike | `gpx_snow_cover`, `gpx_snow_history`, `gpx_mobile_coverage` | Keep satellite observations separate from forecasts. Clouds can hide the surface. Missing phone tests mean unknown coverage. Predictions in supported regions are labeled separately. |
| Prepare a course for race day | `gpx_waypoints`, `gpx_to_fit`, `gpx_fit_to_gpx`, `gpx_poster` | Check the water stops survived the export, then create a poster from the course. |

**Try the course workflow with no personal data.** From this repository, run `python examples/roundtrip.py` with Python 3.10 or later. It sends a fictional route, verifies that both stops survived FIT conversion, and saves the file. The [example walkthrough](examples/README.md) explains how to check the result.

**Cursor plugin.** The [manifest](.cursor-plugin/plugin.json) connects the full hosted server and bundles the [course check skill](skills/gpx-course-check/SKILL.md). No credentials or hooks are needed. Follow the [local setup](clients/README.md#cursor), then ask “Send the fictional Lantern Ridge sample to GPX Toys and check which stops survived the FIT export.” Expect five track points and Blue Well followed by Kite Hill. Review both tool calls. The sample exercise uses only its bundled data.

The [complete catalog](https://gpx.toys/api/v1/tools) includes track editing, privacy zones, timestamp correction, repair, route comparison, sensor summaries and file conversion. For HTTP integrations see [OpenAPI](https://gpx.toys/gpx-openapi.json).

The [REST API](https://gpx.toys/gpx-api) requires no API key. Cross-origin browser requests are unsupported (CORS is disabled). Use an HTTP client or a server-side integration.

## Privacy and limits

- Get permission before sending any route or sensor data, even to remove sensitive points. The service processes submitted files in memory. Clients and intermediaries may retain their own histories. Use the [browser tools](https://gpx.toys/) for local editing when the original must stay on the device.
- Provider lookups need `allow_external` after approval. Review the provider and data sent first. The regional 4G fallback additionally needs `include_predictions`. Check local conditions independently. Satellite observations and phone tests cannot guarantee safety or emergency communication.
- Only use `allow_share` after reviewing the route with its owner. Anyone with a generated viewer link or embed can recover the location data.
- Pass files inline. Never submit web addresses, credentials or local file paths. File results use `file.base64`. Some chat clients cannot handle large files or save binary results. Use the web equivalent if needed.
- Allow up to 1 MiB per JSON request, 10,000 points across inputs, 4 MiB per response and 30 POSTs per minute per IP. For rate limits, wait as instructed by the server.

This repository contains connection files and examples for the hosted service. [Privacy](https://gpx.toys/privacy) · [Terms](https://gpx.toys/terms) · [Publisher](https://gpx.toys/company) · [Report a problem](SECURITY.md)
