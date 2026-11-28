import random
from fastmcp import FastMCP

# Initializing new MCP server
mcp = FastMCP(name="Demo MCP server")

# tool decorator
@mcp.tool
def roll_dice(n_dice: int = 1) -> list[int]:
    return [random.randint(1,6) for i in range(n_dice)]

# these tools will be available in list_tools method
@mcp.tool
def add_numbers(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    mcp.run(transport='http', host='0.0.0.0', port=3000)