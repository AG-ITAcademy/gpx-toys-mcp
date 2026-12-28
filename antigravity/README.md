# GPX Toys for Google Antigravity

Review a revised race course, compare hiking start times or make a poster and two short videos from a GPX track. Try any of the three with the fictional Juniper Loop files included here.

## Install from source

You need [Antigravity and its `agy` CLI](https://antigravity.google/docs/build-plugins/) and internet access to [GPX Toys](https://gpx.toys/gpx-mcp-server). No GPX Toys account, API key or local server is required.

From a new working directory, download the public integration repository and check this plugin before installing it.

```sh
git clone --depth 1 https://github.com/AG-ITAcademy/gpx-toys-mcp.git
cd gpx-toys-mcp
agy plugin validate --strict ./antigravity
agy plugin install ./antigravity
agy plugin list
```

Open a fresh Antigravity conversation with GPX Toys enabled. Keep tool approvals on. The plugin connects one MCP server, `routes`, at `https://gpx.toys/mcp`. The client may prefix tool names. If you already use GPX Toys through another connection, choose only one for your conversation.

## Try a sample

**Race organizer** · `gpx-race`

> Send both fictional Juniper Loop files to GPX Toys. What changed for runners, and do the aid stations survive FIT export?

The course grew by about 326 m and gained 30 m of ascent. Fox Meadow moved. Check the two stops against the converted FIT course. Ask for a participant note and a printable PDF route card when ready.

**Hiker** · `gpx-hike`

> Use the fictional Juniper Loop with GPX Toys. Compare morning and evening daylight without contacting outside providers.

Compare nine arrival checkpoints on each two-hour outing. Four fall after dark on the evening trip. For a real route you can separately opt into arrival weather, observed ground snow and nearby phone tests. Missing data leaves a gap. Check current local trail reports before relying on any plan.

**Creator** · `gpx-story`

> Send the fictional Juniper Loop to GPX Toys for a dark poster, animated profile and portrait flyover. Keep the results private.

Expect a PNG poster and two silent MP4 clips. Choose a destination before saving. If a chat client cuts off a large file, [run the terminal example](https://github.com/AG-ITAcademy/gpx-toys-mcp/tree/main/workflows#run-from-a-terminal) from the repository root with `python workflows/run_journey.py story`. Use `race` for the FIT and PDF or `hike` for the daylight comparison. The examples default to fictional files.

## What leaves your device

Antigravity handles your conversation and tool results under your account settings. GPX Toys processes the GPX documents sent through MCP, which may contain start and finish locations, timestamps, names and sensor data. Choose only files you have permission to share. Redact sensitive details locally before sending. A route outline can still reveal locations.

The three skills ask for permission before using real tracks. The hike skill asks separately about MET Norway (rounded checkpoint locations and heights), NASA (regional snow tiles), RTR-NetTest (a coarse route rectangle) and optional German or Swiss 4G predictions. None are required for the demos. The plugin includes no scripts, hooks, scheduled jobs or global rules. It does not publish your results.

Remove the plugin with `agy plugin uninstall gpx-toys`. Saved exports remain yours to manage.

[Support](mailto:support@gpx.toys) · [Privacy](https://gpx.toys/privacy) · [Terms](https://gpx.toys/terms) · [Publisher](https://gpx.toys/company) · [Integration license](https://github.com/AG-ITAcademy/gpx-toys-mcp/blob/main/LICENSE.md)
