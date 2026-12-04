# MCP Python Example

A simple **Model Context Protocol (MCP)** server implemented in Python. This project demonstrates the MCP server structure and exposes:

- Two tools: `my_tool` and `add_numbers`
- One resource template: `greeting:{name}`

MCP provides a standard way for AI applications and tools to communicate. An MCP server exposes capabilities, while an MCP client (such as the MCP Inspector or an AI host) discovers and calls them.

**Repository:** [jayamoorthi/mcpExample](https://github.com/jayamoorthi/mcpExample)

**README:** [View the project documentation on GitHub](https://github.com/jayamoorthi/mcpExample/blob/main/README.md)

**Source code:** [Browse all project files](https://github.com/jayamoorthi/mcpExample/tree/main)

### Clone this project

```powershell
git clone https://github.com/jayamoorthi/mcpExample.git
cd mcpExample
```

## Project structure

```text
mcpExaple/
├── server.py          # MCP server: tools and resource definitions
├── agent              # Reserved/empty file for agent integration
├── requirements.txt   # Python dependencies
├── myenv/             # Local Python virtual environment
└── README.md          # Project documentation
```

## What this server contains

### Tools

Tools are actions that an MCP client can invoke.

| Tool | Parameters | Result |
|---|---|---|
| `my_tool` | None | `Hello, World!` |
| `add_numbers` | `a: int`, `b: int` | Sum of `a` and `b` |

### Resource

The `greeting:{name}` resource returns a greeting for the supplied name. For example:

```text
greeting:Alice
```

returns:

```text
Hello, Alice!
```

## Prerequisites

Install the following software:

1. **Python 3.10 or later**
2. **Node.js and npm** for the MCP Inspector
3. **uv** for MCP development commands

Verify the installations:

```powershell
python --version
node --version
npm --version
uv --version
```

## Installation

Open PowerShell in the project directory:

```powershell
cd C:\StudyPython\AiAgent\Mcp\mcpExaple
```

Create a virtual environment if one does not already exist:

```powershell
python -m venv myenv
```

Activate it on Windows:

```powershell
.\myenv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow local scripts for the current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\myenv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The dependencies currently declared in `requirements.txt` are:

- `uv`
- `mcp[cli]>=2.0.0,<3.0.0`

## Run the server directly

The server uses the standard `stdio` transport by default:

```powershell
python server.py
```

A server running over `stdio` waits for MCP messages on standard input and returns MCP responses on standard output. It does not provide a normal web page or terminal menu.

Stop it with `Ctrl+C` when running locally in a terminal.

## Run with the MCP CLI

The MCP package provides development tools for running and debugging a server:

```powershell
mcp dev server.py
```

For an explicitly named server object, use:

```powershell
mcp dev server.py:mcp
```

To run the server through the MCP CLI without Inspector:

```powershell
mcp run server.py
```

Run this command instead if you already have an MCP client configured to connect through `stdio`:

```powershell
mcp run server.py:mcp
```

## MCP Inspector

MCP Inspector is a local browser-based tool for listing server capabilities and testing tools and resources interactively.

### Start Inspector

Make sure Node.js is installed, then run:

```powershell
mcp dev server.py:mcp
```
OR 

mcp dev server.py

http://127.0.0.1:6274/?MCP_INSPECTOR_API_TOKEN=657ffd8d7409ab61ca41233f27177478373660793aa5374e115acbd4f314c3cb

The command launches the local Inspector and a proxy process for the MCP server. Your terminal should print an Inspector URL, normally similar to:

```text
http://localhost:6274
```

Open that URL in a browser. If the browser does not open automatically, use the URL printed by the command.

![alt text](image.png)

### Test the server

1. Wait for the MCP connection status to show **Connected**.
2. Open the **Tools** section.
3. Select `my_tool` and click **Run**.
4. Verify the result is `Hello, World!`.
5. Select `add_numbers`.
6. Enter values for `a` and `b`, for example `10` and `25`.
7. Run the tool and verify that the result is `35`.
8. Open the **Resources** section.
9. Enter a URI such as `greeting:Alice`.
10. Verify that the resource returns `Hello, Alice!`.

![alt text](image-3.png)

![alt text](image-4.png)

![alt text](image-5.png)

![alt text](image-6.png)

![alt text](image-7.png)

![alt text](image-8.png)

![alt text](image-9.png)

Use the Inspector's console/request view to see MCP JSON-RPC messages and troubleshoot errors.

## Add a new tool

Add a function to `server.py` and decorate it with `@mcp.tool()`:

```python
@mcp.tool()
def multiply(a: int, b: int):
    return a * b
```

Restart the server or restart the Inspector connection after editing the file.

## Add a new resource

Use a URI template as the resource name:

```python
@mcp.resource("user:{user_id}")
def get_user(user_id: str):
    return f"User profile for {user_id}"
```

## Conclusion

This project demonstrates how to build a small MCP server with Python and test it locally using MCP Inspector.

### What we learned

- **MCP fundamentals:** How MCP clients discover and communicate with MCP servers through a standard protocol.
- **Tools:** How to expose callable Python functions using the `@mcp.tool()` decorator.
- **Resources:** How to create URI-based resource templates using `@mcp.resource()`.
- **Python packaging:** How to use a virtual environment and `requirements.txt` to manage project dependencies.
- **Local development:** How to run an MCP server directly or with the MCP CLI.
- **Testing and debugging:** How MCP Inspector helps test tools, resources, connection status, and JSON-RPC traffic.
- **Server extensibility:** How to expand the example with new tools and resources for real-world AI applications.

This project is a practical foundation for creating AI agents that need access to structured tools and external capabilities. The same MCP server pattern can be extended for databases, APIs, file operations, business workflows, or local applications.

## Stop the application

Press `Ctrl+C` in the terminal running the server or Inspector.
