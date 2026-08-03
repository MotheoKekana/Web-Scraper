#!/usr/bin/env python3
"""
Simple Book Scraper - Scrapes books from books.toscrape.com
"""

import requests
from bs4 import BeautifulSoup
import csv

# Get the webpage
print("Scraping books...")
response = requests.get('https://books.toscrape.com/')
soup = BeautifulSoup(response.text, 'html.parser')

# Find all books
books = soup.find_all('article', class_='product_pod')

# Save to CSV
with open('books.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Title', 'Price', 'Rating', 'Availability'])
    
    for book in books:
        # Get the data
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        rating = book.find('p', class_='star-rating')['class'][1]
        availability = book.find('p', class_='instock availability').text.strip()
        
        # Write to CSV
        writer.writerow([title, price, rating, availability])
        print(f"{title[:30]}...")

print(f"Done! Saved {len(books)} books to books.csv")

if __name__ == "__main__":
    pass 