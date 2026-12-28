# Connect GPX Toys

Choose one client and [try the three-point test](#check-the-connection). The public endpoint uses Streamable HTTP at `https://gpx.toys/mcp`. You can connect without an API key or a local server.

If you already have a configuration file, merge the `gpx-toys` entry and keep your other servers. Review tool requests before approving them. When a tool receives a track, the client sends the supplied data to GPX Toys.

## Claude Code

Run this in your project directory. By default, the connection is private to you in that project.

```sh
claude mcp add --transport http gpx-toys https://gpx.toys/mcp
```

In Claude Code, run `/mcp` to check the connection. [Claude Code setup and scope](https://code.claude.com/docs/en/mcp)

## Codex

```sh
codex mcp add gpx-toys --url https://gpx.toys/mcp
codex mcp list
```

For manual setup, add this [TOML snippet](codex.toml) to `~/.codex/config.toml` instead. Start a new CLI session and check `/mcp`.

```toml
[mcp_servers.gpx-toys]
url = "https://gpx.toys/mcp"
```

The IDE extension also accepts the URL under **MCP servers → Add server → Streamable HTTP**. [Codex MCP settings](https://developers.openai.com/codex/mcp/)

## VS Code with GitHub Copilot

In the Command Palette, run **MCP: Add Server**, select **HTTP**, paste `https://gpx.toys/mcp` and name the server `gpx-toys`. Choose **Global → Copilot Global** for personal use.

For a shared workspace using Copilot, the equivalent [JSON snippet](copilot.json) goes in the project's root `.mcp.json`. The wildcard makes all tools available. Approvals still apply.

```json
{
  "mcpServers": {
    "gpx-toys": {
      "type": "http",
      "url": "https://gpx.toys/mcp",
      "tools": ["*"]
    }
  }
}
```

If your file starts with `servers`, check which format your installation uses before editing it. [VS Code setup](https://code.visualstudio.com/docs/agent-customization/mcp-servers) and [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Cursor

Add this [JSON snippet](cursor.json) to `.cursor/mcp.json` in your project. For all local projects, use `~/.cursor/mcp.json`.

```json
{
  "mcpServers": {
    "gpx-toys": {
      "url": "https://gpx.toys/mcp"
    }
  }
}
```

[Cursor MCP configuration](https://cursor.com/docs/context/mcp)

## Check the connection

Paste this into your client. The three points are fictional.

```text
Use the GPX Toys tool gpx_analyze once with the following XML as the gpx
argument. Report distance, ascent and descent in metres. Use only this
input. Do not read local files, look anything up or create a share link.

<gpx version="1.1" creator="Demo" xmlns="http://www.topografix.com/GPX/1/1">
  <trk><trkseg>
    <trkpt lat="0.1" lon="-30.1"><ele>120</ele></trkpt>
    <trkpt lat="0.102" lon="-30.096"><ele>140</ele></trkpt>
    <trkpt lat="0.101" lon="-30.092"><ele>135</ele></trkpt>
  </trkseg></trk>
</gpx>
```

Expand the tool call. Look for `gpx_analyze` and a summary of **955.75 m** with **20 m ascent** and **5 m descent**. A chat answer alone cannot confirm the connection.

If no call appears, check the selected workspace, tool permissions and URL. You can also [run the Python example](../examples/README.md) to test the endpoint independently of your client.
