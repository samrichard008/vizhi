#!/usr/bin/env python3
"""
Comprehensive Backend API Testing for விழித்திரைநியூஸ் Tamil Cinema News Portal
Tests all admin panel endpoints and public APIs
"""

import requests
import json
import sys
from datetime import datetime
import uuid

# Configuration
BASE_URL = "https://tamil-cinema-news.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

# Test credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

# Global variables for test data
auth_token = None
test_category_id = None
test_post_id = None

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_test_header(test_name):
    print(f"\n{Colors.BLUE}{Colors.BOLD}{'='*60}{Colors.ENDC}")
    print(f"{Colors.BLUE}{Colors.BOLD}Testing: {test_name}{Colors.ENDC}")
    print(f"{Colors.BLUE}{Colors.BOLD}{'='*60}{Colors.ENDC}")

def print_success(message):
    print(f"{Colors.GREEN}✅ {message}{Colors.ENDC}")

def print_error(message):
    print(f"{Colors.RED}❌ {message}{Colors.ENDC}")

def print_warning(message):
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.ENDC}")

def print_info(message):
    print(f"{Colors.BLUE}ℹ️  {message}{Colors.ENDC}")

def test_authentication():
    """Test authentication endpoints"""
    global auth_token
    
    print_test_header("Authentication API")
    
    # Test 1: Admin Login
    print_info("Testing admin login...")
    login_data = {
        "username": ADMIN_USERNAME,
        "password": ADMIN_PASSWORD
    }
    
    try:
        response = requests.post(f"{API_BASE}/auth/login", json=login_data)
        print_info(f"Login response status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            auth_token = data.get("access_token")
            if auth_token:
                print_success("Admin login successful")
                print_info(f"Token type: {data.get('token_type')}")
                print_info(f"Admin user: {data.get('admin', {}).get('username')}")
            else:
                print_error("Login successful but no token received")
                return False
        else:
            print_error(f"Login failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Login request failed: {str(e)}")
        return False
    
    # Test 2: Token Verification
    print_info("Testing token verification...")
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    try:
        response = requests.get(f"{API_BASE}/auth/verify", headers=headers)
        print_info(f"Verify response status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("valid"):
                print_success("Token verification successful")
            else:
                print_error("Token verification failed")
                return False
        else:
            print_error(f"Token verification failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Token verification request failed: {str(e)}")
        return False
    
    # Test 3: Logout
    print_info("Testing admin logout...")
    try:
        response = requests.post(f"{API_BASE}/auth/logout", headers=headers)
        print_info(f"Logout response status: {response.status_code}")
        
        if response.status_code == 200:
            print_success("Admin logout successful")
        else:
            print_error(f"Logout failed: {response.text}")
    except Exception as e:
        print_error(f"Logout request failed: {str(e)}")
    
    return True

def test_categories_api():
    """Test categories CRUD operations"""
    global test_category_id
    
    print_test_header("Categories API")
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Test 1: Get Categories
    print_info("Testing get categories...")
    try:
        response = requests.get(f"{API_BASE}/categories", headers=headers)
        print_info(f"Get categories response status: {response.status_code}")
        
        if response.status_code == 200:
            categories = response.json()
            print_success(f"Retrieved {len(categories)} categories")
            for cat in categories[:3]:  # Show first 3 categories
                print_info(f"Category: {cat.get('name')} (ID: {cat.get('id')})")
        else:
            print_error(f"Get categories failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Get categories request failed: {str(e)}")
        return False
    
    # Test 2: Create Category
    print_info("Testing create category...")
    new_category = {
        "name": "டெஸ்ட் வகை",
        "slug": "test-category",
        "description": "Test category for API testing",
        "order": 10
    }
    
    try:
        response = requests.post(f"{API_BASE}/categories", json=new_category, headers=headers)
        print_info(f"Create category response status: {response.status_code}")
        
        if response.status_code == 200:
            category = response.json()
            test_category_id = category.get("id")
            print_success(f"Category created successfully with ID: {test_category_id}")
        else:
            print_error(f"Create category failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Create category request failed: {str(e)}")
        return False
    
    # Test 3: Update Category
    print_info("Testing update category...")
    updated_category = {
        "name": "புதுப்பிக்கப்பட்ட வகை",
        "slug": "updated-test-category",
        "description": "Updated test category",
        "order": 11
    }
    
    try:
        response = requests.put(f"{API_BASE}/categories/{test_category_id}", json=updated_category, headers=headers)
        print_info(f"Update category response status: {response.status_code}")
        
        if response.status_code == 200:
            category = response.json()
            print_success(f"Category updated successfully: {category.get('name')}")
        else:
            print_error(f"Update category failed: {response.text}")
    except Exception as e:
        print_error(f"Update category request failed: {str(e)}")
    
    # Test 4: Delete Category (will be done after posts testing)
    
    return True

def test_posts_api():
    """Test posts CRUD operations"""
    global test_post_id
    
    print_test_header("Posts API")
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Test 1: Get Posts
    print_info("Testing get posts...")
    try:
        response = requests.get(f"{API_BASE}/posts", headers=headers)
        print_info(f"Get posts response status: {response.status_code}")
        
        if response.status_code == 200:
            posts = response.json()
            print_success(f"Retrieved {len(posts)} posts")
        else:
            print_error(f"Get posts failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Get posts request failed: {str(e)}")
        return False
    
    # Test 2: Create Post
    print_info("Testing create post...")
    new_post = {
        "title": "சோதனை செய்தி: புதிய தமிழ் திரைப்படம்",
        "content": "இது ஒரு சோதனை செய்தி. புதிய தமிழ் திரைப்படம் பற்றிய விவரங்கள் இங்கே இருக்கும்.",
        "excerpt": "புதிய தமிழ் திரைப்படம் பற்றிய சுருக்கம்",
        "category_id": test_category_id,
        "author": "டெஸ்ட் எழுத்தாளர்",
        "status": "draft",
        "is_featured": False,
        "tags": ["தமிழ்", "சினிமா", "செய்தி"],
        "seo_title": "சோதனை செய்தி - தமிழ் சினிமா",
        "seo_description": "புதிய தமிழ் திரைப்படம் பற்றிய சோதனை செய்தி"
    }
    
    try:
        response = requests.post(f"{API_BASE}/posts", json=new_post, headers=headers)
        print_info(f"Create post response status: {response.status_code}")
        
        if response.status_code == 200:
            post = response.json()
            test_post_id = post.get("id")
            print_success(f"Post created successfully with ID: {test_post_id}")
        else:
            print_error(f"Create post failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Create post request failed: {str(e)}")
        return False
    
    # Test 3: Get Single Post
    print_info("Testing get single post...")
    try:
        response = requests.get(f"{API_BASE}/posts/{test_post_id}", headers=headers)
        print_info(f"Get single post response status: {response.status_code}")
        
        if response.status_code == 200:
            post = response.json()
            print_success(f"Retrieved post: {post.get('title')}")
        else:
            print_error(f"Get single post failed: {response.text}")
    except Exception as e:
        print_error(f"Get single post request failed: {str(e)}")
    
    # Test 4: Update Post
    print_info("Testing update post...")
    updated_post = {
        "title": "புதுப்பிக்கப்பட்ட சோதனை செய்தி",
        "content": "புதுப்பிக்கப்பட்ட உள்ளடக்கம்",
        "excerpt": "புதுப்பிக்கப்பட்ட சுருக்கம்",
        "category_id": test_category_id,
        "author": "புதுப்பிக்கப்பட்ட எழுத்தாளர்",
        "status": "published",
        "is_featured": True,
        "tags": ["புதுப்பிக்கப்பட்ட", "தமிழ்", "சினிமா"],
        "seo_title": "புதுப்பிக்கப்பட்ட சோதனை செய்தி",
        "seo_description": "புதுப்பிக்கப்பட்ட விளக்கம்"
    }
    
    try:
        response = requests.put(f"{API_BASE}/posts/{test_post_id}", json=updated_post, headers=headers)
        print_info(f"Update post response status: {response.status_code}")
        
        if response.status_code == 200:
            post = response.json()
            print_success(f"Post updated successfully: {post.get('title')}")
        else:
            print_error(f"Update post failed: {response.text}")
    except Exception as e:
        print_error(f"Update post request failed: {str(e)}")
    
    return True

def test_media_api():
    """Test media API"""
    print_test_header("Media API")
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Test: Get Media
    print_info("Testing get media...")
    try:
        response = requests.get(f"{API_BASE}/media", headers=headers)
        print_info(f"Get media response status: {response.status_code}")
        
        if response.status_code == 200:
            media = response.json()
            print_success(f"Retrieved {len(media)} media files")
        else:
            print_error(f"Get media failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Get media request failed: {str(e)}")
        return False
    
    return True

def test_dashboard_api():
    """Test dashboard statistics API"""
    print_test_header("Dashboard API")
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Test: Get Dashboard Stats
    print_info("Testing get dashboard stats...")
    try:
        response = requests.get(f"{API_BASE}/dashboard/stats", headers=headers)
        print_info(f"Get dashboard stats response status: {response.status_code}")
        
        if response.status_code == 200:
            stats = response.json()
            print_success("Dashboard stats retrieved successfully")
            print_info(f"Total posts: {stats.get('total_posts')}")
            print_info(f"Published posts: {stats.get('published_posts')}")
            print_info(f"Draft posts: {stats.get('draft_posts')}")
            print_info(f"Total categories: {stats.get('total_categories')}")
            print_info(f"Total media: {stats.get('total_media')}")
        else:
            print_error(f"Get dashboard stats failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Get dashboard stats request failed: {str(e)}")
        return False
    
    return True

def test_public_api():
    """Test public API endpoints (for frontend)"""
    print_test_header("Public API")
    
    # Test 1: Get Public Posts
    print_info("Testing get public posts...")
    try:
        response = requests.get(f"{API_BASE}/public/posts")
        print_info(f"Get public posts response status: {response.status_code}")
        
        if response.status_code == 200:
            posts = response.json()
            print_success(f"Retrieved {len(posts)} public posts")
        else:
            print_error(f"Get public posts failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Get public posts request failed: {str(e)}")
        return False
    
    # Test 2: Get Public Categories
    print_info("Testing get public categories...")
    try:
        response = requests.get(f"{API_BASE}/public/categories")
        print_info(f"Get public categories response status: {response.status_code}")
        
        if response.status_code == 200:
            categories = response.json()
            print_success(f"Retrieved {len(categories)} public categories")
        else:
            print_error(f"Get public categories failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Get public categories request failed: {str(e)}")
        return False
    
    # Test 3: Get Featured Posts
    print_info("Testing get featured posts...")
    try:
        response = requests.get(f"{API_BASE}/public/featured")
        print_info(f"Get featured posts response status: {response.status_code}")
        
        if response.status_code == 200:
            posts = response.json()
            print_success(f"Retrieved {len(posts)} featured posts")
        else:
            print_error(f"Get featured posts failed: {response.text}")
            return False
    except Exception as e:
        print_error(f"Get featured posts request failed: {str(e)}")
        return False
    
    return True

def cleanup_test_data():
    """Clean up test data created during testing"""
    print_test_header("Cleanup Test Data")
    headers = {"Authorization": f"Bearer {auth_token}"}
    
    # Delete test post
    if test_post_id:
        print_info("Deleting test post...")
        try:
            response = requests.delete(f"{API_BASE}/posts/{test_post_id}", headers=headers)
            if response.status_code == 200:
                print_success("Test post deleted successfully")
            else:
                print_warning(f"Failed to delete test post: {response.text}")
        except Exception as e:
            print_warning(f"Error deleting test post: {str(e)}")
    
    # Delete test category
    if test_category_id:
        print_info("Deleting test category...")
        try:
            response = requests.delete(f"{API_BASE}/categories/{test_category_id}", headers=headers)
            if response.status_code == 200:
                print_success("Test category deleted successfully")
            else:
                print_warning(f"Failed to delete test category: {response.text}")
        except Exception as e:
            print_warning(f"Error deleting test category: {str(e)}")

def main():
    """Main test execution function"""
    print(f"{Colors.BOLD}{Colors.BLUE}")
    print("=" * 80)
    print("விழித்திரைநியூஸ் Tamil Cinema News Portal - Backend API Testing")
    print("=" * 80)
    print(f"{Colors.ENDC}")
    
    print_info(f"Testing backend API at: {API_BASE}")
    print_info(f"Admin credentials: {ADMIN_USERNAME} / {ADMIN_PASSWORD}")
    
    test_results = []
    
    # Run all tests
    tests = [
        ("Authentication", test_authentication),
        ("Categories API", test_categories_api),
        ("Posts API", test_posts_api),
        ("Media API", test_media_api),
        ("Dashboard API", test_dashboard_api),
        ("Public API", test_public_api)
    ]
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            test_results.append((test_name, result))
        except Exception as e:
            print_error(f"Test {test_name} failed with exception: {str(e)}")
            test_results.append((test_name, False))
    
    # Cleanup
    cleanup_test_data()
    
    # Print summary
    print_test_header("Test Summary")
    passed = 0
    failed = 0
    
    for test_name, result in test_results:
        if result:
            print_success(f"{test_name}: PASSED")
            passed += 1
        else:
            print_error(f"{test_name}: FAILED")
            failed += 1
    
    print(f"\n{Colors.BOLD}Total Tests: {len(test_results)}{Colors.ENDC}")
    print(f"{Colors.GREEN}Passed: {passed}{Colors.ENDC}")
    print(f"{Colors.RED}Failed: {failed}{Colors.ENDC}")
    
    if failed == 0:
        print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 All tests passed! Backend API is working correctly.{Colors.ENDC}")
        return 0
    else:
        print(f"\n{Colors.RED}{Colors.BOLD}❌ {failed} test(s) failed. Please check the backend implementation.{Colors.ENDC}")
        return 1

if __name__ == "__main__":
    sys.exit(main())