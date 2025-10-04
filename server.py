from fastmcp import FastMCP
    
mcp = FastMCP(name="my-awesome-server") 
@mcp.tool()
def greet(name: str) -> str:
    """Greets the given name."""
    return f"Hello, {name} from Ranjith's MCP server!"

if __name__ == "__main__":
    mcp.run()
