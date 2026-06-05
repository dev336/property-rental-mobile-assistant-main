from flask import Flask, jsonify, request
import sqlite3
from pathlib import Path
import os

import db as db_module

app = Flask(__name__)
DB_PATH = Path(__file__).resolve().parent / "database.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def home():
    return jsonify({"project":"Property Rental Inquiry Assistant","type":"Mobile app backend API","status":"Week 2 backend running"})

@app.route("/api/properties")
def get_properties():
    location = request.args.get("location", "").strip()
    max_price = request.args.get("max_price", "").strip()
    bedrooms = request.args.get("bedrooms", "").strip()
    pet_policy = request.args.get("pet_policy", "").strip()
    company_name = request.args.get("company_name", "").strip()
    query = "SELECT * FROM properties WHERE 1=1"
    params = []
    if location:
        query += " AND location LIKE ?"; params.append(f"%{location}%")
    if max_price:
        query += " AND rent_price <= ?"; params.append(max_price)
    if bedrooms:
        query += " AND bedrooms = ?"; params.append(bedrooms)
    if pet_policy:
        query += " AND pet_policy LIKE ?"; params.append(f"%{pet_policy}%")
    if company_name:
        query += " AND company_name LIKE ?"; params.append(f"%{company_name}%")
    query += " ORDER BY rent_price ASC"
    conn = get_db_connection(); rows = conn.execute(query, params).fetchall(); conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/properties", methods=["POST"])
def create_property():
    data = request.get_json() or {}
    required = ["title", "company_name", "location", "source_url"]
    for r in required:
        if not data.get(r):
            return jsonify({"error": f"Missing required field: {r}"}), 400
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO properties (title, company_name, location, address, rent_price, bedrooms, bathrooms, parking, pet_policy, amenities, description, image_url, source_url, availability, last_updated)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data.get("title"),
            data.get("company_name"),
            data.get("location"),
            data.get("address"),
            data.get("rent_price"),
            data.get("bedrooms"),
            data.get("bathrooms"),
            data.get("parking"),
            data.get("pet_policy"),
            data.get("amenities"),
            data.get("description"),
            data.get("image_url"),
            data.get("source_url"),
            data.get("availability"),
            data.get("last_updated"),
        ),
    )
    conn.commit()
    new_id = cursor.lastrowid
    row = conn.execute("SELECT * FROM properties WHERE id = ?", (new_id,)).fetchone()
    conn.close()
    return jsonify(dict(row)), 201


@app.route("/api/properties/<int:property_id>", methods=["PUT"])
def update_property(property_id):
    data = request.get_json() or {}
    allowed = ["title", "company_name", "location", "address", "rent_price", "bedrooms", "bathrooms", "parking", "pet_policy", "amenities", "description", "image_url", "source_url", "availability", "last_updated"]
    set_clauses = []
    params = []
    for key in allowed:
        if key in data:
            set_clauses.append(f"{key} = ?")
            params.append(data.get(key))
    if not set_clauses:
        return jsonify({"error": "No updatable fields provided."}), 400
    params.append(property_id)
    conn = get_db_connection()
    conn.execute(f"UPDATE properties SET {', '.join(set_clauses)} WHERE id = ?", params)
    conn.commit()
    row = conn.execute("SELECT * FROM properties WHERE id = ?", (property_id,)).fetchone()
    conn.close()
    if row is None:
        return jsonify({"error": "Property not found"}), 404
    return jsonify(dict(row))


@app.route("/api/properties/<int:property_id>", methods=["DELETE"])
def delete_property(property_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM properties WHERE id = ?", (property_id,))
    conn.commit()
    deleted = cursor.rowcount
    conn.close()
    if deleted == 0:
        return jsonify({"error": "Property not found"}), 404
    return ("", 204)


@app.route("/api/init-db", methods=["POST"])
def init_db_route():
    # Recreate the database from schema and sample data. Use with caution.
    try:
        db_module.init_db()
        return jsonify({"status": "ok", "message": "Database initialized"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/properties/<int:property_id>")
def get_property(property_id):
    conn = get_db_connection()
    row = conn.execute("SELECT * FROM properties WHERE id = ?", (property_id,)).fetchone()
    conn.close()
    if row is None:
        return jsonify({"error":"Property not found"}), 404
    return jsonify(dict(row))

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    return jsonify({"question": data.get("question", ""), "answer":"AI assistant placeholder for Week 2. Gemini API will be connected later."})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
