# Langfuse MCP Server

A Model Context Protocol (MCP) server that provides tools to query and interact with Langfuse traces, enabling Claude Code to access your Langfuse observability data directly.

## Features

This MCP server exposes four powerful tools for querying Langfuse:

- **`langfuse_list_traces`** - List recent traces with pagination
- **`langfuse_get_trace`** - Get detailed information about a specific trace including all observations
- **`langfuse_search_traces`** - Search traces by name
- **`langfuse_search_by_session`** - Find all traces for a specific session ID

## Prerequisites

- Python 3.12 or higher
- A Langfuse account with API credentials
- Claude Code CLI installed

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/langfuse-mcp.git
   cd langfuse-mcp
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root:
   ```bash
   # Langfuse Configuration
   # Get your keys from https://cloud.langfuse.com or your self-hosted instance

   LANGFUSE_PUBLIC_KEY=pk-lf-your-public-key
   LANGFUSE_SECRET_KEY=sk-lf-your-secret-key

   # Optional: Override the default Langfuse host
   # Default is https://cloud.langfuse.com
   LANGFUSE_HOST=https://cloud.langfuse.com
   ```

## Adding to Claude Code

### Method 1: Project-Level Configuration (Recommended)

Add the MCP server to your project's Claude Code configuration:

1. Edit `.claude.json` in your home directory (`~/.claude.json`)
2. Add the Langfuse MCP server to the project's `mcpServers` section:

```json
{
  "projects": {
    "/path/to/your/project": {
      "mcpServers": {
        "langfuse": {
          "type": "stdio",
          "command": "/path/to/langfuse-mcp/venv/bin/python",
          "args": [
            "/path/to/langfuse-mcp/langfuse_server.py"
          ]
        }
      }
    }
  }
}
```

**Important:** Replace `/path/to/langfuse-mcp` and `/path/to/your/project` with the actual absolute paths.

### Method 2: Global Configuration

To make the Langfuse MCP server available to all projects:

1. Edit `~/.claude.json`
2. Add to the global `mcpServers` section (create it if it doesn't exist):

```json
{
  "mcpServers": {
    "langfuse": {
      "type": "stdio",
      "command": "/path/to/langfuse-mcp/venv/bin/python",
      "args": [
        "/path/to/langfuse-mcp/langfuse_server.py"
      ]
    }
  }
}
```

### Restart Claude Code

After configuration, restart Claude Code for the changes to take effect.

## Usage

Once configured, Claude Code can use the Langfuse tools directly:

### Example 1: Search traces by session
```
Get all traces for session f001b943-9acd-408d-995a-b5a60af94049
```

### Example 2: List recent traces
```
Show me the last 10 traces from Langfuse
```

### Example 3: Get detailed trace information
```
Get the full details for trace d64b233c7d7a7bac561fda5053c5b00b
```

## Available Tools

### `langfuse_list_traces`
List recent Langfuse traces.

**Parameters:**
- `limit` (optional, default: 10) - Maximum number of traces to return

**Returns:**
- List of traces with id, name, timestamp, and metadata

### `langfuse_get_trace`
Get detailed information about a specific trace.

**Parameters:**
- `trace_id` (required) - The unique identifier of the trace

**Returns:**
- Full trace details including id, name, input, output, metadata, session_id, user_id, tags, and all observations

### `langfuse_search_traces`
Search traces by name.

**Parameters:**
- `name` (required) - The name of traces to search for
- `limit` (optional, default: 10) - Maximum number of traces to return

**Returns:**
- List of matching traces with id and name

### `langfuse_search_by_session`
Find all traces for a specific session ID.

**Parameters:**
- `session_id` (required) - The session ID to search for
- `limit` (optional, default: 10) - Maximum number of traces to return

**Returns:**
- List of traces with id, name, timestamp, session_id, and metadata

## Development

### Testing the Server

You can test the MCP server locally:

```bash
source venv/bin/activate
python langfuse_server.py
```

The server runs in stdio mode, so it will wait for input. Use Ctrl+C to stop it.

### Project Structure

```
langfuse-mcp/
├── langfuse_server.py    # Main MCP server implementation
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (not in git)
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Troubleshooting

### Server not appearing in Claude Code

1. Check that the paths in `~/.claude.json` are absolute paths
2. Verify the virtual environment exists at the specified path
3. Restart Claude Code after making configuration changes
4. Check Claude Code logs for any error messages

### Authentication errors

1. Verify your Langfuse credentials are correct in `.env`
2. Check that you have access to the Langfuse instance (cloud or self-hosted)
3. Ensure the `LANGFUSE_HOST` is correctly set for self-hosted instances

### Timeout errors when fetching traces

The Langfuse API may be slow for large traces. This is normal and the tools will still work for listing and searching traces.

## Technologies

- **[FastMCP](https://github.com/jlowin/fastmcp)** - Fast, Pythonic way to build MCP servers
- **[Langfuse Python SDK](https://github.com/langfuse/langfuse-python)** - Official Langfuse Python client
- **[Model Context Protocol](https://modelcontextprotocol.io/)** - Open protocol for AI-application integration

## License

MIT

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Resources

- [Langfuse Documentation](https://langfuse.com/docs)
- [Model Context Protocol Documentation](https://modelcontextprotocol.io/docs)
- [Claude Code Documentation](https://docs.anthropic.com/en/docs/agents/claude-code)
