# Property Rental Inquiry Assistant

## Project Type
Mobile application with Flask backend API.

## Team Members
- Dev Patel
- Arya Patel
- Dhaval

## Updated Project Idea
The Property Rental Inquiry Assistant is a mobile app that helps users find rental properties in Regina from multiple property websites in one place.

The app will fetch or collect publicly available rental listing data from websites such as Mainstreet Equity, Avenue Living, Avana Living, and similar rental websites. Users can view listings in the mobile app, filter/search listings, and open the original listing website to contact the property manager or book a viewing.

## Technology
- Flutter: mobile app frontend
- Flask: backend API
- SQLite: database
- Python Requests + BeautifulSoup: planned property fetching
- Gemini API: planned AI assistant
- Git/GitHub: version control

## Week 2 Completed
- Flask backend API skeleton
- SQLite schema
- Sample property data
- Mobile app Flutter skeleton
- API service in Flutter
- Property model in Flutter
- Property listing screen
- Redirect button to original listing website
- Website fetching/scraper skeleton
- Week 2 checklist document

## Run Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python db.py
python app.py
```

## Run Mobile App
```bash
cd mobile_app
flutter pub get
flutter run
```
