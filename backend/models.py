from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum
import uuid

class PostStatus(str, Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"

class AdPosition(str, Enum):
    HEADER = "header"
    SIDEBAR = "sidebar"
    FOOTER = "footer"
    CONTENT = "content"

class PageStatus(str, Enum):
    DRAFT = "draft"
    PUBLISHED = "published"

class MenuTarget(str, Enum):
    SELF = "_self"
    BLANK = "_blank"

# Auth Models
class AdminLogin(BaseModel):
    username: str
    password: str

class AdminUser(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    username: str
    email: str
    role: str = "admin"
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Post Models
class PostCreate(BaseModel):
    title: str
    content: str
    excerpt: Optional[str] = None
    featured_image: Optional[str] = None
    category_id: Optional[str] = None
    author: str
    status: PostStatus = PostStatus.DRAFT
    is_featured: bool = False
    tags: List[str] = []
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None

class Post(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    content: str
    excerpt: Optional[str] = None
    featured_image: Optional[str] = None
    category_id: Optional[str] = None
    author: str
    status: PostStatus = PostStatus.DRAFT
    is_featured: bool = False
    tags: List[str] = []
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    published_at: Optional[datetime] = None

# Category Models
class CategoryCreate(BaseModel):
    name: str
    slug: Optional[str] = None
    description: Optional[str] = None
    parent_id: Optional[str] = None
    order: int = 0

class Category(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    slug: str
    description: Optional[str] = None
    parent_id: Optional[str] = None
    order: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Media Models
class MediaCreate(BaseModel):
    filename: str
    original_name: str
    url: str
    file_type: str
    file_size: int
    alt_text: Optional[str] = None
    caption: Optional[str] = None

class Media(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    filename: str
    original_name: str
    url: str
    file_type: str
    file_size: int
    alt_text: Optional[str] = None
    caption: Optional[str] = None
    uploaded_at: datetime = Field(default_factory=datetime.utcnow)

# Page Models
class PageCreate(BaseModel):
    title: str
    slug: Optional[str] = None
    content: str
    template: str = "default"
    status: PageStatus = PageStatus.DRAFT
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None

class Page(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    slug: str
    content: str
    template: str = "default"
    status: PageStatus = PageStatus.DRAFT
    seo_title: Optional[str] = None
    seo_description: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

# Menu Models
class MenuItemCreate(BaseModel):
    title: str
    url: str
    parent_id: Optional[str] = None
    order: int = 0
    target: MenuTarget = MenuTarget.SELF
    is_active: bool = True

class MenuItem(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    url: str
    parent_id: Optional[str] = None
    order: int = 0
    target: MenuTarget = MenuTarget.SELF
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Ad Models
class AdCreate(BaseModel):
    title: str
    image_url: str
    link_url: str
    position: AdPosition
    is_active: bool = True
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None

class Ad(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    image_url: str
    link_url: str
    position: AdPosition
    is_active: bool = True
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Link Models
class LinkCreate(BaseModel):
    title: str
    url: str
    category: str
    description: Optional[str] = None
    is_active: bool = True

class Link(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    url: str
    category: str
    description: Optional[str] = None
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Dashboard Models
class DashboardStats(BaseModel):
    total_posts: int
    published_posts: int
    draft_posts: int
    total_categories: int
    total_media: int
    recent_posts: List[Dict[str, Any]]

class MenuReorderRequest(BaseModel):
    items: List[Dict[str, Any]]  # [{id: str, order: int}]