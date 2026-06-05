"""
Website fetching module for Property Rental Inquiry Assistant.

This is the Week 2 fetching/scraper skeleton.
Before scraping real websites, check robots.txt, terms of use, and whether an official API/feed exists.
"""
from dataclasses import dataclass
from typing import List, Optional
import requests
from bs4 import BeautifulSoup

@dataclass
class PropertyListing:
    title: str
    company_name: str
    location: str
    address: Optional[str]
    rent_price: Optional[int]
    bedrooms: Optional[int]
    bathrooms: Optional[int]
    parking: Optional[str]
    pet_policy: Optional[str]
    amenities: Optional[str]
    description: Optional[str]
    image_url: Optional[str]
    source_url: str
    availability: Optional[str]

def fetch_html(url: str) -> BeautifulSoup:
    headers = {"User-Agent": "PropertyRentalAssistantStudentProject/1.0"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")

def fetch_mainstreet_listings() -> List[PropertyListing]:
    # TODO Week 3: parse real listing cards if allowed.
    return []

def fetch_avenue_living_listings() -> List[PropertyListing]:
    # TODO Week 3: parse real listing cards if allowed.
    return []

def fetch_avana_living_listings() -> List[PropertyListing]:
    # TODO Week 3: parse real listing cards if allowed.
    return []

def fetch_all_listings() -> List[PropertyListing]:
    listings = []
    listings.extend(fetch_mainstreet_listings())
    listings.extend(fetch_avenue_living_listings())
    listings.extend(fetch_avana_living_listings())
    return listings

if __name__ == "__main__": print(f"Fetched {len(fetch_all_listings())} listings.")
