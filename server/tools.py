# def register_tools(mcp):

#     @mcp.tool
#     def health():
#         return {
#             "status": "healthy",
#             "message": "UC Admin MCP is running successfully"
#         }

# #     @mcp.tool
# #     def create_catalog(
# #         catalog_name: str,
# #         owner: str
# #     ):
# #         """
# #         Creates a Unity Catalog catalog.
# #         """

# #         return {
# #             "action": "create_catalog",
# #             "catalog_name": catalog_name,
# #             "owner": owner,
# #             "status": "success"
# #         }

# from server.sql_helper import execute_sql
# @mcp.tool
#     def create_catalog(
#         catalog_name: str
#     ):
#         """
#         Create a Unity Catalog catalog.
#         """

#         sql = f"""
#         CREATE CATALOG IF NOT EXISTS {catalog_name}
#         """

#         execute_sql(sql)

#         return {
#             "status": "SUCCESS",
#             "catalog": catalog_name
#         }

def register_tools(mcp):

    @mcp.tool
    def health():
        return {
            "status": "healthy",
            "message": "UC Admin MCP is running successfully"
        }