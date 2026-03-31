import os
from notion_client import Client
from dotenv import load_dotenv

load_dotenv()
notion = Client(auth=os.environ.get('NOTION_TOKEN'))
db_id = os.environ.get('NOTION_DATABASE_ID')

props = {
  'Name': {'title': {}}, # Title is special, must be 'Name' for a db
  'URL': {'url': {}},
  'Keywords': {'multi_select': {}},
  'Summary Notes': {'rich_text': {}},
  'Date Added': {'date': {}}
}

try:
    notion.databases.update(db_id, properties=props)
    print("Database columns generated successfully.")
except Exception as e:
    print(f"Error: {e}")
