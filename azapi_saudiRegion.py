import requests
import os
import pandas as pd
from tenacity import retry, stop_after_attempt, wait_exponential
import urllib.parse 
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

connection_string = os.getenv("SQL_CONNECTION_STRING")

params = urllib.parse.quote_plus(connection_string)

engine =create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

with engine.connect() as conn:
        result = conn.execute(text("select 'hello world'"))
        print(result.all())

# saudiarabiaeast_url = "https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&$filter=armRegionName eq 'saudiarabiaeast'"

# r = requests.Session()
# @retry(stop=stop_after_attempt(5), wait=wait_exponential(multiplier=1))
# def fetch(url):
#     response = r.get(url)
#     response.raise_for_status()
#     return response.json()

# def get_prices(url):
#     all_data =[]
#     next_link = url 
#     while next_link is not None:   
#         print(f'Records collected : {len(all_data)}') 
#         response_json = fetch(next_link)
#         extracted_items = response_json["Items"]
#         all_data.append(extracted_items)
#         next_link = response_json.get("NextPageLink")
#     df = pd.DataFrame(all_data)
    
#     return df

# df = get_prices(saudiarabiaeast_url)
# df