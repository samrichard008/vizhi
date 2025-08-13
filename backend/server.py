from fastapi import FastAPI, APIRouter
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List
import uuid
from datetime import datetime

# Import admin routes
from admin_routes import router as admin_router
from database import init_default_data

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'vizhiththirainews')]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix for public routes
api_router = APIRouter(prefix="/api")

# Define Models for public API
class StatusCheck(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class StatusCheckCreate(BaseModel):
    client_name: str

# Public API routes
@api_router.get("/")
async def root():
    return {"message": "விழித்திரைநியூஸ் API - Sri Lankan Tamil Cinema News"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.dict()
    status_obj = StatusCheck(**status_dict)
    _ = await db.status_checks.insert_one(status_obj.dict())
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    status_checks = await db.status_checks.find().to_list(1000)
    return [StatusCheck(**status_check) for status_check in status_checks]

# Public content routes for frontend
@api_router.get("/public/posts")
async def get_public_posts(limit: int = 10, category: str = None):
    """Get published posts for public frontend."""
    query = {"status": "published"}
    if category:
        query["category_id"] = category
    
    posts = await db.posts.find(query, {"_id": 0}).sort("published_at", -1).limit(limit).to_list(limit)
    return posts

@api_router.get("/public/categories")
async def get_public_categories():
    """Get categories for public frontend."""
    categories = await db.categories.find({}, {"_id": 0}).sort("order", 1).to_list(100)
    return categories

@api_router.get("/public/featured")
async def get_featured_posts():
    """Get featured posts for homepage."""
    posts = await db.posts.find({"status": "published", "is_featured": True}, {"_id": 0}).sort("published_at", -1).limit(3).to_list(3)
    return posts

# Include the routers in the main app
app.include_router(api_router)
app.include_router(admin_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def startup_event():
    """Initialize default data on startup."""
    await init_default_data()
    logger.info("விழித்திரைநியூஸ் API started successfully!")

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()