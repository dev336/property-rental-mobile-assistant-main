DROP TABLE IF EXISTS properties;
CREATE TABLE properties (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    company_name TEXT NOT NULL,
    location TEXT NOT NULL,
    address TEXT,
    rent_price INTEGER,
    bedrooms INTEGER,
    bathrooms INTEGER,
    parking TEXT,
    pet_policy TEXT,
    amenities TEXT,
    description TEXT,
    image_url TEXT,
    source_url TEXT NOT NULL,
    availability TEXT,
    last_updated TEXT
);
