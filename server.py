from mcp.server import MCPServer

mcp = MCPServer("Demo Server")


@mcp.tool()
def my_tool():
    return "Hello, World!"


@mcp.tool()
def add_numbers(a: int, b: int):
    return a + b


@mcp.resource("greeting:{name}")
def greet(name: str):
    return f"Hello, {name}!"


@mcp.prompt("greet_user")
def greet_user(name: str):
    return f"Hello, {name}! Welcome to the Demo Server."


if __name__ == "__main__":
    mcp.run()
