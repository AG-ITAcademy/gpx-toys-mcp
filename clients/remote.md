# Connect a remote MCP client

Use the GPX Toys Streamable HTTP endpoint with no API key. Check your installed version against the linked client documentation. These are configuration examples. Map rendering depends on the client.

Merge the entry with any existing servers. Keep approval prompts enabled. Run the [fictional connection check](README.md#check-the-connection) before using personal data. Remove only the GPX Toys entry to disconnect.

## GitHub Copilot · VS Code

[.vscode/mcp.json](https://code.visualstudio.com/docs/agent-customization/mcp-servers)

```json
{
  "servers": {
    "gpx-toys": {
      "type": "http",
      "url": "https://gpx.toys/mcp"
    }
  }
}
```

## Cline

[cline_mcp_settings.json](https://docs.cline.bot/mcp/mcp-overview)

```json
{
  "mcpServers": {
    "gpx-toys": {
      "type": "streamableHttp",
      "url": "https://gpx.toys/mcp",
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

## Windsurf

[mcp_config.json](https://docs.devin.ai/windsurf/plugins/cascade/mcp)

```json
{
  "mcpServers": {
    "gpx-toys": {
      "serverUrl": "https://gpx.toys/mcp"
    }
  }
}
```

## Zed

[settings.json](https://zed.dev/docs/ai/mcp)

```json
{
  "context_servers": {
    "gpx-toys": {
      "url": "https://gpx.toys/mcp"
    }
  }
}
```

## OpenClaw

[openclaw.json](https://docs.openclaw.ai/tools/mcp)

```json
{
  "mcp": {
    "servers": {
      "gpx-toys": {
        "url": "https://gpx.toys/mcp",
        "transport": "streamable-http",
        "enabled": true
      }
    }
  }
}
```

After saving, run `openclaw mcp doctor gpx-toys --probe`. The [three optional skills](../README.md#install-a-gpx-skill) use the same server.

## Continue

[config.yaml](https://docs.continue.dev/customize/deep-dives/mcp-examples)

```yaml
mcpServers:
  - name: GPX Toys
    type: streamable-http
    url: https://gpx.toys/mcp
```

## JetBrains AI Assistant

[MCP · HTTP](https://www.jetbrains.com/help/ai-assistant/mcp.html)

```json
{
  "mcpServers": {
    "gpx-toys": {
      "url": "https://gpx.toys/mcp"
    }
  }
}
```

## Microsoft Copilot Studio

[Add a tool → MCP → No authentication](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent)

Use a tenant where you are authorized to add a tool. Check your data policies first. Choose a custom MCP server, name it GPX Toys and enter the following URL. Review tool access before publishing any agent.

```text
https://gpx.toys/mcp
```
