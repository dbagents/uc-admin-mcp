def register_tools(mcp):

    @mcp.tool
    def health():
        return {
            "status": "healthy",
            "message": "UC Admin MCP is running successfully"
        }

    @mcp.tool
    def create_catalog(catalog_name: str):
        return {
            "action": "create_catalog",
            "catalog_name": catalog_name,
            "status": "success"
        }

    @mcp.tool
    def create_foreign_catalog(
        catalog_name: str,
        connection_name: str
    ):
        return {
            "action": "create_foreign_catalog",
            "catalog_name": catalog_name,
            "connection_name": connection_name,
            "status": "success"
        }

    @mcp.tool
    def grant_catalog_access(
        principal: str,
        catalog_name: str
    ):
        return {
            "action": "grant_catalog_access",
            "principal": principal,
            "catalog_name": catalog_name,
            "status": "success"
        }

    @mcp.tool
    def grant_schema_access(
        principal: str,
        catalog_name: str,
        schema_name: str
    ):
        return {
            "action": "grant_schema_access",
            "principal": principal,
            "catalog_name": catalog_name,
            "schema_name": schema_name,
            "status": "success"
        }

    @mcp.tool
    def grant_table_access(
        principal: str,
        catalog_name: str,
        schema_name: str,
        table_name: str
    ):
        return {
            "action": "grant_table_access",
            "principal": principal,
            "catalog_name": catalog_name,
            "schema_name": schema_name,
            "table_name": table_name,
            "status": "success"
        }

    @mcp.tool
    def show_permissions(
        object_name: str
    ):
        return {
            "action": "show_permissions",
            "object_name": object_name,
            "status": "success"
        }