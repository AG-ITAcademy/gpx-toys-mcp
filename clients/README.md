# Connect GPX Toys

Choose one client and [check the connection](#check-the-connection). The public endpoint uses Streamable HTTP at `https://gpx.toys/mcp`. You can connect without an API key or a local server.

If you already have a configuration file, merge the `gpx-toys` entry and keep your other servers. These connections expose the full hosted catalog. Review the selected tools, their inputs and your client's automatic approval settings before you use them. When a tool receives a track, the client sends the supplied data to GPX Toys. Keep personal files out of installation tests.

## Claude Code

For guided race reviews, hiking plans and artwork, install [GPX Toys Trails](claude/README.md) with its three skills and hosted connector.

```text
/plugin install gpx-toys-trails --marketplace AG-ITAcademy/gpx-toys-mcp
```

For a standalone connection without the skills, follow the steps below. Check for an existing connection first.

Run this in your project directory. By default, the connection is private to you in that project.

```sh
claude mcp add --transport http gpx-toys https://gpx.toys/mcp
claude mcp get gpx-toys
```

Check the URL and connection status. In Claude Code, run `/mcp` and try the guide below. To remove the local entry, run `claude mcp remove gpx-toys --scope local` in the same project. [Claude Code setup and scope](https://code.claude.com/docs/en/mcp)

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

The IDE extension also accepts the URL under **MCP servers → Add server → Streamable HTTP**. To disconnect the CLI entry, run `codex mcp remove gpx-toys`. For a manual setup, remove only that TOML section and restart. [Codex MCP settings](https://developers.openai.com/codex/mcp/)

## VS Code with GitHub Copilot

[Review in VS Code](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522gpx-toys%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fgpx.toys%252Fmcp%2522%257D) · [Review in VS Code Insiders](https://vscode.dev/redirect?url=vscode-insiders%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522gpx-toys%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fgpx.toys%252Fmcp%2522%257D)

These Microsoft redirect links request the desktop editor's [installation preview](https://code.visualstudio.com/api/extension-guides/ai/mcp#install-an-mcp-server-from-configuration). Confirm the name `gpx-toys`, transport `http` and URL `https://gpx.toys/mcp` before installing. Cancel if the address differs. If the link is blocked or your version uses the native Copilot configuration, use the following steps.

Open **Chat: Open Customizations → MCP Servers → Add Server**, select **HTTP**, paste `https://gpx.toys/mcp` and name the server `gpx-toys`. Choose **Global → Copilot Global** for personal use.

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

To disconnect, remove the server from the same configuration where you installed it. If your file starts with `servers`, check which format your installation uses before editing it. [VS Code setup](https://code.visualstudio.com/docs/agent-customization/mcp-servers) and [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Cursor

Choose **one** of these local options to avoid duplicate connections.

### Plugin with the course check

Copy this repository's contents, including the hidden `.cursor-plugin` directory, into a new `~/.cursor/plugins/local/gpx-toys/` directory. The manifest should be at `~/.cursor/plugins/local/gpx-toys/.cursor-plugin/plugin.json`. Reload the editor and look under **Customize** for the GPX Toys server and `gpx-course-check` skill. Managed installations can restrict local plugins.

> Run the GPX Toys course check. Send only the fictional Lantern Ridge sample to GPX Toys. Report the track point count and stop names after FIT conversion.

Look for `gpx_to_fit` followed by `gpx_fit_to_gpx`, then five track points and **Blue Well → Kite Hill**. A shortened binary result cannot establish a successful conversion. For a local file, use the [Python walkthrough](../examples/README.md). To uninstall this local copy, move the `gpx-toys` plugin folder out of `~/.cursor/plugins/local/` and reload. [Local plugin testing](https://cursor.com/docs/plugins#test-plugins-locally)

### Server only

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

Reload, inspect the server in **Customize**, and try the guide below. With the Cursor Agent CLI you can check `agent mcp list`, approve the reviewed entry with `agent mcp enable gpx-toys`, and run `agent mcp list-tools gpx-toys` to check for `gpx_guide` and `gpx_to_fit`. Use `agent mcp disable gpx-toys` to disable it. Remove just the `gpx-toys` entry from the same configuration file and reload to disconnect. [Cursor MCP configuration](https://cursor.com/docs/context/mcp)

## Perplexity

[Import the GPX Toys plugin from GitHub](perplexity/README.md) to include a course review skill. For a connector alone, open **Plugins → Add custom → Add MCP connector → Remote** in your personal account. Enter **GPX Toys** and `https://gpx.toys/mcp`. Under **Advanced**, select **Streamable HTTP** and **None** for authentication. Review the acknowledgement and choose **Add as plugin**. Connect if prompted and [test with a fictional course](perplexity/README.md#check-the-connection).

[Perplexity remote connector guide](https://www.perplexity.ai/help-center/en/articles/13915507-adding-custom-remote-connectors)

## Mistral Vibe

In your own workspace open **Context → [Connectors](https://chat.mistral.ai/connections) → New connector → Add custom connector**. Enter `https://gpx.toys/mcp` as the server and **GPX Toys** as the title. Check that authentication shows **No Authentication**, then select **Add connector**. Choose the connector in a new chat. Keep tool approvals enabled.

> Ask GPX Toys to call gpx_demo with scenario shield. How many points did the fictional privacy edit remove? What might the remaining path reveal?

Inspect the call for **23 removed points**. The remaining route may still reveal sensitive places. To disconnect, open **My connectors** and manage the GPX Toys entry in the same workspace.

[Mistral custom connector guide](https://docs.mistral.ai/vibe/work/web/connectors/mcp-connectors)

## Other MCP clients

[Configuration examples for Cline, Windsurf, Zed, OpenClaw, Continue, JetBrains AI Assistant and Microsoft Copilot Studio](remote.md). Check each client's remote MCP support and approval settings.

## Check the connection

Start with a guide that needs no location or route.

> Call GPX Toys gpx_guide with topic reduce and language en. Show the steps and the sample link. Do not send a file.

Expand the actual call. Expect a guide with steps and a sample URL. To check a track operation too, run the following separately.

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
