# salesforce-account-management-mcp

Configure Salesforce hosted MCP servers with AI by setting up an external client app and custom connectors in Claude, Cursor, Gemini and ChatGPT.

## Additional MCP servers

### Ubersuggest (Cursor)

Remote Streamable HTTP MCP for SEO tools (keyword research, domain analysis, backlinks, site audit). Auth is OAuth with your Ubersuggest account.

Project config lives in [`.cursor/mcp.json`](.cursor/mcp.json). Example copy: [`examples/ubersuggest-cursor-mcp.json`](examples/ubersuggest-cursor-mcp.json).

```json
{
  "mcpServers": {
    "ubersuggest": {
      "url": "https://ubersuggest-mcp.neilpatelapi.com/mcp"
    }
  }
}
```

1. Open **Cursor Settings → MCP**.
2. Confirm `ubersuggest` appears (from project `.cursor/mcp.json`), or paste the JSON above into your user/`~/.cursor/mcp.json`.
3. Click **Connect** / authenticate and complete the Ubersuggest OAuth sign-in.
4. Restart the agent chat if tools do not appear yet.

Endpoint: `https://ubersuggest-mcp.neilpatelapi.com/mcp`
