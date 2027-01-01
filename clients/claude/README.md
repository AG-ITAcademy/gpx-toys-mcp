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

## What leaves the chat

Examples send a scenario and language to GPX Toys. Real route operations send the selected track and options to https://gpx.toys/mcp with your permission. A track can reveal locations, times, names and sensor readings. Removing the endpoints from an export still sends the original to GPX Toys. For an edit before sharing, start on the website.

Optional hiking lookups can send approximate locations or map areas to MET Norway, NASA GIBS and RTR-NetTest after a separate choice. Missing observations mean conditions are unknown. Check local guidance before heading out. The skills do not post results or create public links to your files.

[Setup](https://gpx.toys/gpx-mcp-server) · [Privacy](https://gpx.toys/privacy) · [Support](https://gpx.toys/support)
