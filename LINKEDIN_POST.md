# LinkedIn Post — MCP Python Example

🚀 Built a simple MCP project using Python!

I recently created a beginner-friendly **Model Context Protocol (MCP)** server that demonstrates how AI applications can discover and invoke tools and resources through a standardized interface.

The project exposes:

✅ `my_tool` — returns “Hello, World!”
✅ `add_numbers` — adds two integer values
✅ `greeting:{name}` — generates a personalized greeting

📂 Project Structure

- `server.py` — MCP tools and resources
- `requirements.txt` — project dependencies
- `myenv/` — Python virtual environment
- `agent` — reserved for agent integration
- `README.md` — complete setup and usage guide

🛠️ Tech Stack

- Python
- MCP Python SDK
- uv
- Node.js / npm
- MCP Inspector

One of the most useful parts of the project is MCP Inspector. It provides a browser-based interface for testing server capabilities and inspecting MCP JSON-RPC communication.

Local setup is simple:

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
mcp dev server.py:mcp
```

The Inspector lets you:

1. Connect to the MCP server
2. Discover available tools and resources
3. Run `my_tool`
4. Test `add_numbers`
5. Retrieve `greeting:{name}`
6. Inspect requests and responses

This is a practical starting point for developers exploring MCP, AI agents, tool integration, and extensible Python applications.

📚 GitHub Repository: https://github.com/jayamoorthi/mcpExample

📖 README Guide: https://github.com/jayamoorthi/mcpExample/blob/main/README.md

💻 Source Code: https://github.com/jayamoorthi/mcpExample/tree/main

🎯 Conclusion — What I learned:

• How MCP clients and servers communicate through a standard protocol
• How to expose Python functions as MCP tools
• How to create URI-based MCP resources
• How to manage dependencies with a virtual environment and requirements file
• How to run and debug MCP servers using the MCP CLI
• How MCP Inspector simplifies tool and resource testing
• How to extend the server for databases, APIs, file operations, and AI agent workflows

This project was a practical first step toward building AI applications with extensible, reusable tools and capabilities.

📌 A complete setup guide, run instructions, screenshots, troubleshooting steps, and project lessons are available in the README.

#Python #MCP #AI #ArtificialIntelligence #AIAgents #DeveloperTools #OpenSource #SoftwareDevelopment #MachineLearning #LLM
