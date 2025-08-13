import React, { useState, useEffect } from 'react';
import { useAuth } from '../../contexts/AuthContext';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { 
  FileText, 
  FolderOpen, 
  Image, 
  TrendingUp,
  Eye,
  Calendar,
  Users
} from 'lucide-react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const Dashboard = () => {
  const { getAuthHeaders } = useAuth();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardStats();
  }, []);

  const fetchDashboardStats = async () => {
    try {
      const response = await axios.get(`${API}/dashboard/stats`, {
        headers: getAuthHeaders()
      });
      setStats(response.data);
    } catch (error) {
      console.error('Failed to fetch dashboard stats:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="space-y-6">
        <h1 className="text-2xl font-bold text-gray-900">டாஷ்போர்ட்</h1>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {[...Array(4)].map((_, i) => (
            <Card key={i} className="animate-pulse">
              <CardContent className="p-6">
                <div className="h-16 bg-gray-200 rounded"></div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    );
  }

  const statCards = [
    {
      title: 'மொத்த பதிவுகள்',
      value: stats?.total_posts || 0,
      icon: FileText,
      color: 'text-blue-600',
      bgColor: 'bg-blue-100'
    },
    {
      title: 'வெளியிடப்பட்டவை',
      value: stats?.published_posts || 0,
      icon: Eye,
      color: 'text-green-600',
      bgColor: 'bg-green-100'
    },
    {
      title: 'வரைவுகள்',
      value: stats?.draft_posts || 0,
      icon: Calendar,
      color: 'text-orange-600',
      bgColor: 'bg-orange-100'
    },
    {
      title: 'வகைகள்',
      value: stats?.total_categories || 0,
      icon: FolderOpen,
      color: 'text-purple-600',
      bgColor: 'bg-purple-100'
    }
  ];

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-gray-900">டாஷ்போர்ட்</h1>
        <div className="text-sm text-gray-500">
          விழித்திரைநியூஸ் நிர்வாக பலகம்
        </div>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {statCards.map((stat, index) => (
          <Card key={index} className="hover:shadow-lg transition-shadow">
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">{stat.title}</p>
                  <p className="text-3xl font-bold text-gray-900">{stat.value}</p>
                </div>
                <div className={`p-3 rounded-full ${stat.bgColor}`}>
                  <stat.icon className={`h-6 w-6 ${stat.color}`} />
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {/* Recent Posts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center">
              <FileText className="mr-2 h-5 w-5" />
              சமீபத்திய பதிவுகள்
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {stats?.recent_posts?.slice(0, 5).map((post, index) => (
                <div key={index} className="flex items-center space-x-3 p-3 rounded-lg hover:bg-gray-50">
                  <div className={`w-2 h-2 rounded-full ${
                    post.status === 'published' ? 'bg-green-500' : 'bg-orange-500'
                  }`}></div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-gray-900 truncate">
                      {post.title}
                    </p>
                    <p className="text-xs text-gray-500">
                      {post.author} • {new Date(post.created_at).toLocaleDateString('ta-IN')}
                    </p>
                  </div>
                  <span className={`px-2 py-1 text-xs rounded-full ${
                    post.status === 'published' 
                      ? 'bg-green-100 text-green-800' 
                      : 'bg-orange-100 text-orange-800'
                  }`}>
                    {post.status === 'published' ? 'வெளியிடப்பட்டது' : 'வரைவு'}
                  </span>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle className="flex items-center">
              <TrendingUp className="mr-2 h-5 w-5" />
              விரைவு செயல்கள்
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              <a 
                href="/admin/posts/new" 
                className="flex items-center p-3 rounded-lg hover:bg-gray-50 transition-colors"
              >
                <FileText className="mr-3 h-5 w-5 text-blue-600" />
                <span className="font-medium">புதிய பதிவு எழுது</span>
              </a>
              <a 
                href="/admin/media" 
                className="flex items-center p-3 rounded-lg hover:bg-gray-50 transition-colors"
              >
                <Image className="mr-3 h-5 w-5 text-green-600" />
                <span className="font-medium">மீடியா பதிவேற்று</span>
              </a>
              <a 
                href="/admin/categories" 
                className="flex items-center p-3 rounded-lg hover:bg-gray-50 transition-colors"
              >
                <FolderOpen className="mr-3 h-5 w-5 text-purple-600" />
                <span className="font-medium">வகைகளை நிர்வகி</span>
              </a>
              <a 
                href="/admin/settings" 
                className="flex items-center p-3 rounded-lg hover:bg-gray-50 transition-colors"
              >
                <Users className="mr-3 h-5 w-5 text-orange-600" />
                <span className="font-medium">அமைப்புகள்</span>
              </a>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Welcome Message */}
      <Card className="bg-gradient-to-r from-orange-500 to-orange-600 text-white">
        <CardContent className="p-6">
          <div className="flex items-center justify-between">
            <div>
              <h2 className="text-xl font-bold mb-2">வணக்கம்! விழித்திரைநியூஸ் நிர்வாகிக்கு</h2>
              <p className="text-orange-100">
                இலங்கை தமிழ் சினிமா செய்திகளை நிர்வகிக்க இந்த பலகத்தை பயன்படுத்துங்கள்
              </p>
            </div>
            <div className="hidden md:block">
              <FileText className="h-16 w-16 text-orange-200" />
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  );
};

export default Dashboard;