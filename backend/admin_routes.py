from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import List, Optional
from datetime import datetime, timedelta
import os
import uuid
import shutil
from pathlib import Path

from models import *
from auth import get_current_admin, authenticate_admin, create_access_token
from database import get_database

router = APIRouter(prefix="/api")

# Auth Routes
@router.post("/auth/login")
async def admin_login(login_data: AdminLogin):
    """Admin login endpoint."""
    admin = authenticate_admin(login_data.username, login_data.password)
    if not admin:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    
    access_token_expires = timedelta(minutes=24 * 60)  # 24 hours
    access_token = create_access_token(
        data={"sub": admin["username"], "role": admin["role"]},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "admin": admin
    }

@router.post("/auth/logout")
async def admin_logout(current_admin = Depends(get_current_admin)):
    """Admin logout endpoint."""
    return {"message": "Successfully logged out"}

@router.get("/auth/verify")
async def verify_admin(current_admin = Depends(get_current_admin)):
    """Verify admin token."""
    return {"valid": True, "admin": current_admin}

# Posts Routes
@router.get("/posts", response_model=List[Post])
async def get_posts(
    skip: int = 0,
    limit: int = 10,
    status: Optional[str] = None,
    category_id: Optional[str] = None,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get all posts with pagination and filters."""
    query = {}
    if status:
        query["status"] = status
    if category_id:
        query["category_id"] = category_id
    
    posts = await db.posts.find(query).skip(skip).limit(limit).sort("created_at", -1).to_list(limit)
    return [Post(**post) for post in posts]

@router.get("/posts/{post_id}", response_model=Post)
async def get_post(
    post_id: str,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get single post by ID."""
    post = await db.posts.find_one({"id": post_id})
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return Post(**post)

@router.post("/posts", response_model=Post)
async def create_post(
    post_data: PostCreate,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Create new post."""
    post = Post(**post_data.dict())
    if post.status == PostStatus.PUBLISHED:
        post.published_at = datetime.utcnow()
    
    await db.posts.insert_one(post.dict())
    return post

@router.put("/posts/{post_id}", response_model=Post)
async def update_post(
    post_id: str,
    post_data: PostCreate,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Update existing post."""
    existing_post = await db.posts.find_one({"id": post_id})
    if not existing_post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    updated_data = post_data.dict()
    updated_data["updated_at"] = datetime.utcnow()
    
    if post_data.status == PostStatus.PUBLISHED and existing_post.get("status") != PostStatus.PUBLISHED:
        updated_data["published_at"] = datetime.utcnow()
    
    await db.posts.update_one({"id": post_id}, {"$set": updated_data})
    
    updated_post = await db.posts.find_one({"id": post_id})
    return Post(**updated_post)

@router.delete("/posts/{post_id}")
async def delete_post(
    post_id: str,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Delete post."""
    result = await db.posts.delete_one({"id": post_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Post not found")
    return {"message": "Post deleted successfully"}

# Categories Routes
@router.get("/categories", response_model=List[Category])
async def get_categories(
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get all categories."""
    categories = await db.categories.find().sort("order", 1).to_list(100)
    return [Category(**category) for category in categories]

@router.post("/categories", response_model=Category)
async def create_category(
    category_data: CategoryCreate,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Create new category."""
    if not category_data.slug:
        category_data.slug = category_data.name.lower().replace(" ", "-")
    
    category = Category(**category_data.dict())
    await db.categories.insert_one(category.dict())
    return category

@router.put("/categories/{category_id}", response_model=Category)
async def update_category(
    category_id: str,
    category_data: CategoryCreate,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Update category."""
    if not category_data.slug:
        category_data.slug = category_data.name.lower().replace(" ", "-")
    
    result = await db.categories.update_one(
        {"id": category_id},
        {"$set": category_data.dict()}
    )
    
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Category not found")
    
    updated_category = await db.categories.find_one({"id": category_id})
    return Category(**updated_category)

@router.delete("/categories/{category_id}")
async def delete_category(
    category_id: str,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Delete category."""
    result = await db.categories.delete_one({"id": category_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Category not found")
    return {"message": "Category deleted successfully"}

# Media Routes
@router.get("/media", response_model=List[Media])
async def get_media(
    skip: int = 0,
    limit: int = 20,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get all media files."""
    media = await db.media.find().skip(skip).limit(limit).sort("uploaded_at", -1).to_list(limit)
    return [Media(**m) for m in media]

@router.post("/media/upload", response_model=Media)
async def upload_media(
    file: UploadFile = File(...),
    alt_text: Optional[str] = Form(None),
    caption: Optional[str] = Form(None),
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Upload media file."""
    # Create uploads directory if it doesn't exist
    upload_dir = Path("/app/frontend/public/uploads")
    upload_dir.mkdir(parents=True, exist_ok=True)
    
    # Generate unique filename
    file_extension = file.filename.split(".")[-1] if "." in file.filename else ""
    unique_filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = upload_dir / unique_filename
    
    # Save file
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Create media record
    media = Media(
        filename=unique_filename,
        original_name=file.filename,
        url=f"/uploads/{unique_filename}",
        file_type=file.content_type,
        file_size=file_path.stat().st_size,
        alt_text=alt_text,
        caption=caption
    )
    
    await db.media.insert_one(media.dict())
    return media

@router.delete("/media/{media_id}")
async def delete_media(
    media_id: str,
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Delete media file."""
    media = await db.media.find_one({"id": media_id})
    if not media:
        raise HTTPException(status_code=404, detail="Media not found")
    
    # Delete file from filesystem
    file_path = Path(f"/app/frontend/public{media['url']}")
    if file_path.exists():
        file_path.unlink()
    
    # Delete from database
    await db.media.delete_one({"id": media_id})
    return {"message": "Media deleted successfully"}

# Dashboard Routes
@router.get("/dashboard/stats", response_model=DashboardStats)
async def get_dashboard_stats(
    current_admin = Depends(get_current_admin),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get dashboard statistics."""
    total_posts = await db.posts.count_documents({})
    published_posts = await db.posts.count_documents({"status": "published"})
    draft_posts = await db.posts.count_documents({"status": "draft"})
    total_categories = await db.categories.count_documents({})
    total_media = await db.media.count_documents({})
    
    recent_posts_cursor = db.posts.find({}, {"_id": 0}).sort("created_at", -1).limit(5)
    recent_posts = await recent_posts_cursor.to_list(5)
    
    return DashboardStats(
        total_posts=total_posts,
        published_posts=published_posts,
        draft_posts=draft_posts,
        total_categories=total_categories,
        total_media=total_media,
        recent_posts=recent_posts
    )