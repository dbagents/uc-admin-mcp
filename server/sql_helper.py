from config import WAREHOUSE_ID
from server.databricks_client import get_workspace_client

def execute_sql(statement):

    w = get_workspace_client()

    result = w.statement_execution.execute_statement(
        warehouse_id=WAREHOUSE_ID,
        statement=statement
    )

    return result
