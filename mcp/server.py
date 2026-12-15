"""Local read-only MCP server. No network, shell, installation or write tools."""
from scripts.search_catalog import search, categories, get_entry

def main():
    from mcp.server.fastmcp import FastMCP
    server = FastMCP("All Skills")

    @server.tool()
    def search_catalog(query: str = "", category: str = "", limit: int = 20) -> list[dict]:
        """Search local catalog text; category is a category ID. Results are documentary."""
        return search(query, category, limit)

    @server.tool()
    def list_categories() -> list[dict]:
        """List available catalog categories."""
        return categories()

    @server.tool()
    def get_resource(resource_id: str) -> dict | None:
        """Return one catalog record, or null for an unknown ID."""
        return get_entry(resource_id)

    server.run(transport="stdio")

if __name__ == "__main__":
    main()
