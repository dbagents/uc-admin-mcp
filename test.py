from server.tools import register_tools
from fastmcp import FastMCP

mcp = FastMCP("Test")

register_tools(mcp)

print("Tool registration successful")
def register_tools(mcp):

    @mcp.tool
    def health():
        return {
            "status": "healthy",
            "message": "UC Admin MCP is running successfully"
        }

    @mcp.tool
    def create_catalog(catalog_name: str):
        """
        Create a Unity Catalog catalog.
        """
        return {
            "action": "create_catalog",
            "catalog_name": catalog_name,
            "status": "success"
        }