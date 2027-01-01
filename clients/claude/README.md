# GPX Toys Trails

Compare two versions of a race, choose a departure time or make a keepsake from a route. Start with one of these fictional examples. No file or GPX Toys account is required.

| Skill | Try asking |
| --- | --- |
| Race Director | Compare the two Juniper Loop demo courses. Which aid station moved? Show me the sample FIT. |
| Hiking Companion | Try the hiking demo. Which departure leaves more daylight at the finish? |
| Activity Studio | Show the sample route poster and explain how to make a vertical video. |

Use the [GPX Toys connector](https://claude.ai/directory/gpx-toys) in Claude. Keep approvals enabled. The bundle uses that same server. If a file cannot be opened in chat, use the [web tools](https://gpx.toys/) to work with the original. You can also [try the examples online](https://gpx.toys/playground).

## Claude Code

Run this in Claude Code, review the source and approve the connection only if the server is https://gpx.toys/mcp.

```text
/plugin install gpx-toys-trails --marketplace AG-ITAcademy/gpx-toys-mcp
```

## What the connected server can do

Installing the bundle connects Claude to the full GPX Toys server, including tools beyond the three skills. Check each request before you allow it.

- **Send data.** Claude can send your selected file, exact GPS track, timestamps, names, sensor readings and options to GPX Toys for processing. The examples send only a scenario and language. The original track reaches the server even when you request a privacy edit. To remove personal details before sending, edit locally on the website first.
- **Edit or delete data from a copy.** Tools can delete points, track sections, waypoints, names, timestamps and sensor data from the returned file. They can replace elevations, change times, join or split tracks, convert files and generate artwork or video. They cannot overwrite or delete your original. Save separately and inspect the result.
- **Create shareable links and embeds.** With permission, gpx_share_link, gpx_embed and gpx_webflow create a link or HTML containing route coordinates. Anyone who receives it can copy or forward the route. Links have no expiry or access controls. The server does not publish to a website, send messages or upload to Canva. You choose whether to publish a link, paste an embed or share an export.
- **Send optional requests to other services.** With separate permission, weather tools send rounded locations and elevations to MET Norway. Snow and imagery tools send map areas and dates to NASA GIBS. Terrain and elevation tools request AWS map tiles. Phone coverage checks send a broad area to RTR-NetTest and can use German and Swiss prediction maps. Garmin import can send a public activity ID to Garmin Connect. Missing measurements leave conditions unknown.

The server cannot make payments, change account permissions or access private Garmin accounts. Your chat service may retain inputs and results. Check current local guidance before heading out.

[Setup](https://gpx.toys/gpx-mcp-server) · [Privacy](https://gpx.toys/privacy) · [Support](https://gpx.toys/support)
