import requests
from bs4 import BeautifulSoup
import json
import time
from datetime import datetime
import re
import os
import pandas as pd

output_dir = '../data/raw'

# Score Mapping Table
rating_map = {
    'One': 1,
    'Two': 2,
    'Three': 3,
    'Four': 4,
    'Five': 5
}

# Ensure the output directory exists
os.makedirs(output_dir, exist_ok=True)

num_books = 300  # Number of books to be scraped

base_url = "http://books.toscrape.com"
catalogue_url = "http://books.toscrape.com/catalogue"
# List for storing the list page data
books_list = []

# Obtain page content
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}
page = 1
total_scraped = 0

while total_scraped < num_books:
    # Building Page URLs
    if page == 1:
        url = f"{base_url}/index.html"
    else:
        url = f"{base_url}/catalogue/page-{page}.html"

    print(f"{url}")

    response = requests.get(url, headers=headers, timeout=15)

    if response.status_code != 200:
        print(f"An error occurred in the HTTP request.")
        break

    soup = BeautifulSoup(response.content, 'html.parser')

    # Search for all book elements
    books = soup.find_all('article', class_='product_pod')
    
    # Traverse each book
    for book in books:
        if total_scraped >= num_books:
            break
            
        # 1. Book Title
        title_element = book.find('h3').find('a')
        title = title_element.get('title', '')

        # 2. Price
        price_element = book.find('p', class_='price_color')
        price_text = price_element.text.strip()
        price = float(price_text.replace('£', ''))

        # 3. Scoring
        rating_element = book.find('p', class_='star-rating')
        rating_class = rating_element.get('class', [])
        rating_text = rating_class[1] if len(rating_class) > 1 else 'Unknown'
        rating = rating_map.get(rating_text, 0)

        # 4. Inventory Status
        availability_element = book.find('p', class_='instock availability')
        if availability_element:
            availability = availability_element.text.strip()
        else:
            availability = 'Unknown'

        # 5. Details Page Link
        detail_link = title_element.get('href', '')

        # URL Processing: Converting Relative Paths to Absolute Paths
        if detail_link.startswith('../'):
            detail_link = detail_link.replace('../', '')

        if detail_link.startswith('catalogue/'):
            detail_url = f"{base_url}/{detail_link}"
        else:
            detail_url = f"{catalogue_url}/{detail_link}"

        # Add to List
        books_list.append({
            'title': title,
            'price': price,
            'rating': rating,
            'rating_text': rating_text,
            'availability': availability,
            'detail_url': detail_url
        })

        # total_scraped = total_scraped + 1
        print(f"{title[:60]}")

    page = page + 1
    time.sleep(2)  # Page Turn Delay

df = pd.DataFrame(books_list)

df['description'] = ''
df['upc'] = ''
df['product_type'] = ''
df['price_excl_tax'] = 0.0
df['price_incl_tax'] = 0.0
df['tax'] = 0.0
df['stock_quantity'] = 0
df['num_reviews'] = 0
df['category'] = ''

# Loop through each line and access the detail page
for idx in df.index:
    url = df.loc[idx, 'detail_url']
    book_title = df.loc[idx, 'title']

    print(f"{book_title[:50]}...")
    print(f"   URL: {url}")

    # Request detail page
    resp = requests.get(url, headers=headers, timeout=15)

    soup = BeautifulSoup(resp.content, 'html.parser')

    # 1. Product Description
    desc_block = soup.find('div', id='product_description')
    if desc_block:
        desc_text = desc_block.find_next_sibling('p')
        if desc_text:
            df.loc[idx, 'description'] = desc_text.text.strip()
        else:
            df.loc[idx, 'description'] = 'No description available'
    else:
        df.loc[idx, 'description'] = 'No description available'

    # 2. Product Information Table
    info_table = soup.find('table', class_='table table-striped')
    if info_table:
        rows = info_table.find_all('tr')

        for row in rows:
            key_cell = row.find('th')
            val_cell = row.find('td')

            if key_cell and val_cell:
                key = key_cell.text.strip()
                val = val_cell.text.strip()

                # UPC (Universal Product Code)
                if key == 'UPC':
                    df.loc[idx, 'upc'] = val

                # Product Type
                elif key == 'Product Type':
                    df.loc[idx, 'product_type'] = val

                # Price without tax
                elif key == 'Price (excl. tax)':
                    df.loc[idx, 'price_excl_tax'] = float(val.replace('£', ''))

                # Price with tax
                elif key == 'Price (incl. tax)':
                    df.loc[idx, 'price_incl_tax'] = float(val.replace('£', ''))

                # Tax amount
                elif key == 'Tax':
                    df.loc[idx, 'tax'] = float(val.replace('£', ''))

                # Stock quantity (extract number from "In stock (22 available)")
                elif key == 'Availability':
                    num_match = re.search(r'\((\d+) available\)', val)
                    if num_match:
                        df.loc[idx, 'stock_quantity'] = int(num_match.group(1))
                    else:
                        df.loc[idx, 'stock_quantity'] = 0

                # Number of reviews
                elif key == 'Number of reviews':
                    df.loc[idx, 'num_reviews'] = int(val)

    # 3. Category information (from breadcrumb navigation)
    crumb = soup.find('ul', class_='breadcrumb')
    if crumb:
        links = crumb.find_all('a')
        if len(links) >= 3:
            df.loc[idx, 'category'] = links[2].text.strip()
        else:
            df.loc[idx, 'category'] = 'Default'
    else:
        df.loc[idx, 'category'] = 'Default'

    # Polite delay to avoid server load
    time.sleep(0.5)


df.isnull().sum()

# Generate File Name
csv_name = "books_data.csv"
csv_path = os.path.join(output_dir, csv_name)

# Save as CSV file
df.to_csv(csv_path, index=False, encoding='utf-8')

 df





