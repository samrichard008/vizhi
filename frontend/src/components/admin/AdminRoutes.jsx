import React from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import { useAuth } from '../../contexts/AuthContext';
import AdminLogin from './AdminLogin';
import AdminLayout from './AdminLayout';
import Dashboard from './Dashboard';
import PostsManagement from './PostsManagement';
import CategoriesManagement from './CategoriesManagement';
import MediaManagement from './MediaManagement';

const AdminRoutes = () => {
  const { isAuthenticated, loading } = useAuth();

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-orange-600"></div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <AdminLogin />;
  }

  return (
    <AdminLayout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/posts" element={<PostsManagement />} />
        <Route path="/categories" element={<CategoriesManagement />} />
        <Route path="/media" element={<MediaManagement />} />
        <Route path="/pages" element={<div>Pages Management - Coming Soon</div>} />
        <Route path="/menus" element={<div>Menu Management - Coming Soon</div>} />
        <Route path="/ads" element={<div>Ads Management - Coming Soon</div>} />
        <Route path="/links" element={<div>Links Management - Coming Soon</div>} />
        <Route path="/settings" element={<div>Settings - Coming Soon</div>} />
        <Route path="*" element={<Navigate to="/admin" replace />} />
      </Routes>
    </AdminLayout>
  );
};

export default AdminRoutes;