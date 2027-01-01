# GPX Toys for Perplexity

Compare the previous race course with a new one and see which stops moved. Try the fictional Juniper Loop without a file, an API key or a GPX Toys account.

## Install from GitHub

1. In Perplexity, open **Plugins → Add custom → Import plugin from GitHub**.
2. Paste the folder URL below. Choose your personal account.
3. On the installed plugin page, check for the **gpx-toys** connector and **gpx-course-review** skill. Select **Connect** if prompted. Keep tool approvals on.

```text
https://github.com/AG-ITAcademy/gpx-toys-mcp/tree/main/clients/perplexity
```

The skill requires a plan with Perplexity Computer. Your workspace may limit custom imports. If you only need the connector, use [manual setup](https://github.com/AG-ITAcademy/gpx-toys-mcp/blob/main/clients/README.md#perplexity) instead. Use one installation method to avoid duplicate tools.

## Check the connection

> Use GPX Toys gpx_demo with scenario race and language en. What changed on the fictional Juniper Loop? Which stop moved? Show the sample FIT link.

Expand the tool call. Expect roughly **326 m more distance**, **30 m more ascent** and **Fox Meadow** moved. Pine Spring stays in place. The example is fictional. [View the same example on the web](https://gpx.toys/playground/race-course-changes).

If the connector is missing, check your workspace permissions and the connected server address. The skill alone cannot call GPX Toys. To remove the plugin, open it in **Plugins → Installed** and use its options menu. Check for other workflows using the connector before removing it.

## Data

Only share files you have permission to process. Track coordinates, timestamps and sensors can identify people. The assistant sends tool inputs to [GPX Toys](https://gpx.toys/privacy). External lookups are optional and require separate permission. Never send credentials in a prompt.

[Perplexity import documentation](https://www.perplexity.ai/help-center/en/articles/2026100802-create-or-upload-a-custom-plugin) · [GPX Toys support](https://gpx.toys/support)
