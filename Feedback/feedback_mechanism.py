import os
import uuid
from datetime import datetime
import pandas as pd
from azure.data.tables import TableClient


class FeedbackMechanism:
    def __init__(self, storage_connection_string, table_name):
        self.storage_connection_string = storage_connection_string
        self.table_name = table_name

    def get_table_client(self):
        try:
            table_client = TableClient.from_connection_string(
                conn_str=self.storage_connection_string,
                table_name=self.table_name
            )
            return table_client
        except Exception as e:
            print(f" Error connecting to Azure Table: {e}")
            return None

    def table_to_pandas(self):
        table_client = self.get_table_client()
        rows = table_client.query_entities(query_filter="")
        return pd.DataFrame(list(rows))

    def store_feedback(self, project_name: str,
                       ai_model: str,
                       thumbs: bool,
                       user_query: str,
                       feedback_about_response: str,
                       ai_response: str):

        table_client = self.get_table_client()
        # partition key is needed
        partition_key = project_name
        timestamp_part = datetime.now().strftime("%Y%m%d%H%M%S")
        uuid_part = str(uuid.uuid4())[:8]
        row_key = f"{timestamp_part}-{uuid_part}"

        inserted_data = {
            'PartitionKey': partition_key,
            'RowKey': row_key,
            'AI_Model': ai_model,
            'Project_Name': project_name,  # Stored redundantly for clarity/query flexibility
            'Thumbs': str(thumbs),  # Stored as True/False
            'User_Query': user_query,
            'User_Feedback': feedback_about_response,
            'AI_Response': ai_response

        }

        try:
            # Check if table exists, if so then just insert
            try:
                table_client.create_table()
            except Exception as e:
                print(f"Error : {e}")

            table_client.upsert_entity(entity=inserted_data)

            print(f"✅ Success! Feedback logged for project '{project_name}'. RowKey: {row_key}")

        except Exception as e:
            print(f"❌ Failed to store data in Cosmos DB: {e}")
