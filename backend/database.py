from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'vizhiththirainews')]

async def get_database() -> AsyncIOMotorDatabase:
    """Get database instance."""
    return db

async def init_default_data():
    """Initialize default data for the application."""
    
    # Create default categories
    default_categories = [
        {"id": "1", "name": "சினிமா", "slug": "cinema", "description": "Tamil Cinema News", "order": 1},
        {"id": "2", "name": "விமர்சனம்", "slug": "reviews", "description": "Movie Reviews", "order": 2},
        {"id": "3", "name": "நட்சத்திரங்கள்", "slug": "celebrities", "description": "Celebrity News", "order": 3},
        {"id": "4", "name": "பாக்ஸ் ஆபிஸ்", "slug": "box-office", "description": "Box Office Reports", "order": 4},
        {"id": "5", "name": "நேர்காணல்", "slug": "interviews", "description": "Celebrity Interviews", "order": 5}
    ]
    
    for category in default_categories:
        existing = await db.categories.find_one({"slug": category["slug"]})
        if not existing:
            await db.categories.insert_one(category)
    
    # Create default menu items
    default_menu_items = [
        {"id": "1", "title": "முகப்பு", "url": "/", "order": 1, "is_active": True, "target": "_self"},
        {"id": "2", "title": "சினிமா", "url": "/cinema", "order": 2, "is_active": True, "target": "_self"},
        {"id": "3", "title": "விமர்சனம்", "url": "/reviews", "order": 3, "is_active": True, "target": "_self"},
        {"id": "4", "title": "நட்சத்திரங்கள்", "url": "/celebrities", "order": 4, "is_active": True, "target": "_self"},
        {"id": "5", "title": "பாக்ஸ் ஆபிஸ்", "url": "/box-office", "order": 5, "is_active": True, "target": "_self"},
        {"id": "6", "title": "நேர்காणல்", "url": "/interviews", "order": 6, "is_active": True, "target": "_self"},
        {"id": "7", "title": "டிரெய்லர்", "url": "/trailers", "order": 7, "is_active": True, "target": "_self"},
        {"id": "8", "title": "வரவிருக்கும்", "url": "/upcoming", "order": 8, "is_active": True, "target": "_self"}
    ]
    
    for menu_item in default_menu_items:
        existing = await db.menu_items.find_one({"url": menu_item["url"]})
        if not existing:
            await db.menu_items.insert_one(menu_item)