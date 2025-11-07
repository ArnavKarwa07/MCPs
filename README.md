# MCPs:(Model context protocol)

- Standard (set of rules) for letting AI tolls or LLMs(clients) to connect to data sources or tools(servers)

## Types:

STDIO:

- Use case: Local CLI tools, direct process communication
- How it works: Uses standard ip/op streams
- Best for: Development. testing, local integrations

HTTP/SSE Transport:

- Use case: Remote connections, web deployments
- How it works: HTTP requests + Server-Sent Event for streaming
- Best for: Production deployments, distributed systems

## How to build an MCP server?

- Official MCP SDK
- FastMCP
- FastAPI-MCP

## How to test an MCP server?

- MCP inspector: `npx @modelcontextprotocol/inspector <command>`
- command - is any python command - generally "python file.py"
- Example: `npx @modelcontextprotocol/inspector python fastmcp-calculator.py`
- Example: `npx @modelcontextprotocol/inspector http://127.0.0.1:8000/mcp`
- Example: `npx @modelcontextprotocol/inspector python feed_mcp.py`