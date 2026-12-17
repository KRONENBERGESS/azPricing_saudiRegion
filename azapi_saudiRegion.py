import requests 
import pandas as pd
from tenacity import retry, stop_after_attempt, wait_exponential

r = requests.Session()
saudiarabiaeast_url = "https://prices.azure.com/api/retail/prices?api-version=2023-01-01-preview&$filter=armRegionName eq 'saudiarabiaeast'"

@retry(stop=stop_after_attempt(5), wait=wait_exponential(multiplier=1))
def fetch(url):
    response = r.get(url, timeout=30)
    response.raise_for_status()
    return response.json()



def get_prices(url):
    all_data =[]
    next_link = url 
    while next_link is not None: 

        print(f'Records collected: {len(all_data)}') 

        response_json = fetch(next_link)
        extracted_items = response_json.get("Items", [])
        all_data.extend(extracted_items)
        next_link = response_json.get("NextPageLink")
    df = pd.DataFrame(all_data)   
    df.to_parquet("azsaudieast_pricing.parquet", index = False)
    return df

df = get_prices(saudiarabiaeast_url)
print(df)

