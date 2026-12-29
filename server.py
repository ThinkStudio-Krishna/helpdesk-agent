"""MCP tool wrapper exposing the agent."""
from mcp.server.fastmcp import FastMCP
from agent import app

mcp = FastMCP("helpdesk")

@mcp.tool()
def ask_helpdesk(question: str) -> str:
    """Answer an IT or HR helpdesk question."""
    return app.invoke({"question": question})["answer"]

if __name__ == "__main__":
    mcp.run()
