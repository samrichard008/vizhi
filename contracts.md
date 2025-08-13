# விழித்திரைநியூஸ் Admin Panel - API Contracts

## Overview
Complete content management system for Tamil cinema news portal with admin authentication, content management, and publishing capabilities.

## API Contracts

### Authentication
- `POST /api/auth/login` - Admin login
- `POST /api/auth/logout` - Admin logout
- `GET /api/auth/verify` - Verify admin token

### Posts Management
- `GET /api/posts` - Get all posts (with pagination, filters)
- `GET /api/posts/:id` - Get single post
- `POST /api/posts` - Create new post
- `PUT /api/posts/:id` - Update post
- `DELETE /api/posts/:id` - Delete post
- `PUT /api/posts/:id/publish` - Publish/unpublish post

### Categories Management
- `GET /api/categories` - Get all categories
- `POST /api/categories` - Create category
- `PUT /api/categories/:id` - Update category
- `DELETE /api/categories/:id` - Delete category

### Images/Media Management
- `GET /api/media` - Get all media files
- `POST /api/media/upload` - Upload image/media
- `DELETE /api/media/:id` - Delete media file
- `PUT /api/media/:id` - Update media metadata

### Pages Management
- `GET /api/pages` - Get all static pages
- `POST /api/pages` - Create page
- `PUT /api/pages/:id` - Update page
- `DELETE /api/pages/:id` - Delete page

### Menu Management
- `GET /api/menus` - Get menu items
- `POST /api/menus` - Create menu item
- `PUT /api/menus/:id` - Update menu item
- `DELETE /api/menus/:id` - Delete menu item
- `PUT /api/menus/reorder` - Reorder menu items

### Ads Management
- `GET /api/ads` - Get all ads
- `POST /api/ads` - Create ad
- `PUT /api/ads/:id` - Update ad
- `DELETE /api/ads/:id` - Delete ad
- `PUT /api/ads/:id/status` - Enable/disable ad

### Links Management
- `GET /api/links` - Get external links
- `POST /api/links` - Create link
- `PUT /api/links/:id` - Update link
- `DELETE /api/links/:id` - Delete link

### Dashboard Analytics
- `GET /api/dashboard/stats` - Get dashboard statistics
- `GET /api/dashboard/recent-activity` - Get recent activities

## Database Models

### Posts
```
{
  id: ObjectId,
  title: String,
  content: String,
  excerpt: String,
  featured_image: String,
  category_id: ObjectId,
  author: String,
  status: enum(['draft', 'published', 'archived']),
  is_featured: Boolean,
  tags: [String],
  seo_title: String,
  seo_description: String,
  created_at: Date,
  updated_at: Date,
  published_at: Date
}
```

### Categories
```
{
  id: ObjectId,
  name: String,
  slug: String,
  description: String,
  parent_id: ObjectId,
  order: Number,
  created_at: Date
}
```

### Media
```
{
  id: ObjectId,
  filename: String,
  original_name: String,
  url: String,
  file_type: String,
  file_size: Number,
  alt_text: String,
  caption: String,
  uploaded_at: Date
}
```

### Pages
```
{
  id: ObjectId,
  title: String,
  slug: String,
  content: String,
  template: String,
  status: enum(['draft', 'published']),
  seo_title: String,
  seo_description: String,
  created_at: Date,
  updated_at: Date
}
```

### Menu Items
```
{
  id: ObjectId,
  title: String,
  url: String,
  parent_id: ObjectId,
  order: Number,
  target: enum(['_self', '_blank']),
  is_active: Boolean,
  created_at: Date
}
```

### Ads
```
{
  id: ObjectId,
  title: String,
  image_url: String,
  link_url: String,
  position: enum(['header', 'sidebar', 'footer', 'content']),
  is_active: Boolean,
  start_date: Date,
  end_date: Date,
  created_at: Date
}
```

### Links
```
{
  id: ObjectId,
  title: String,
  url: String,
  category: String,
  description: String,
  is_active: Boolean,
  created_at: Date
}
```

## Frontend Integration
- Replace mock data in `mockData.js` with API calls
- Add admin routes: `/admin/*`
- Add authentication context
- Create admin components for CRUD operations
- Add image upload functionality
- Add rich text editor for content
- Add drag-and-drop for menu reordering

## Security
- JWT-based authentication
- Admin role verification
- File upload validation
- XSS protection for content
- Rate limiting on sensitive endpoints