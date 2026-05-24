'''
Shopify product data scraper & Excel exporter

Author: Ashley Torres Valverde
Description: Script to fetch product data from a Shopify store via JSON API,
             extract key fields (Name, SKU, URLs, and Price), and export the 
             structured data into an Excel file using Pandas.
Date: May 2026
'''

import requests
import pandas as pd

# Set up the URL to get all products 
url = "url"  # change the value for your url 

print("Connecting with page...")
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    products = []
    
    print("products. Processing...")
    
    for prod in data['products']:
        name = prod['title']
        
        # Build a URL of the product
        url_prod = f"base-url/{prod['handle']}" # change base-url for your url 
        
        # Get the URL image
        url_imag = prod['images'][0]['src'] if prod['images'] else "no image"
        
        # Get the price
        price = prod['variants'][0]['price'] if prod['variants'] else "0"
        
        # Get SKU
        sku = prod['variants'][0]['sku'] if prod['variants'] else "no code"
        
        # Save data
        products.append({
            "NAME": name,
            "SKU": sku,
            "URL PROD": url_prod,
            "URL IMG": url_imag,
            "PRICE": float(price) 
        })
    
    # Convert data to a Pandas DataFrame
    df = pd.DataFrame(products)
    
    file_name = "products.xlsx"
    df.to_excel(file_name, index=False)
    
    print(f"\nSuccess")

else:
    print(f"Error: {response.status_code}")