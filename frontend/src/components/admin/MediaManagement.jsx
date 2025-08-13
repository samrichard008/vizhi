import React, { useState, useEffect, useRef } from 'react';
import { useAuth } from '../../contexts/AuthContext';
import { Card, CardContent, CardHeader, CardTitle } from '../ui/card';
import { Button } from '../ui/button';
import { Input } from '../ui/input';
import { Label } from '../ui/label';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '../ui/dialog';
import { Plus, Upload, Trash2, Image as ImageIcon, FileText, Download } from 'lucide-react';
import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

const MediaManagement = () => {
  const { getAuthHeaders } = useAuth();
  const [media, setMedia] = useState([]);
  const [loading, setLoading] = useState(true);
  const [showUploadDialog, setShowUploadDialog] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploadData, setUploadData] = useState({
    alt_text: '',
    caption: ''
  });
  const fileInputRef = useRef(null);

  useEffect(() => {
    fetchMedia();
  }, []);

  const fetchMedia = async () => {
    try {
      const response = await axios.get(`${API}/media`, {
        headers: getAuthHeaders()
      });
      setMedia(response.data);
    } catch (error) {
      console.error('Failed to fetch media:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (file) {
      setSelectedFile(file);
    }
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    
    if (!selectedFile) {
      alert('தயவுசெய்து ஒரு கோப்பு தேர்ந்தெடுக்கவும்');
      return;
    }

    setUploading(true);
    
    try {
      const formData = new FormData();
      formData.append('file', selectedFile);
      formData.append('alt_text', uploadData.alt_text);
      formData.append('caption', uploadData.caption);

      await axios.post(`${API}/media/upload`, formData, {
        headers: {
          ...getAuthHeaders(),
          'Content-Type': 'multipart/form-data'
        }
      });

      fetchMedia();
      resetUploadForm();
      setShowUploadDialog(false);
    } catch (error) {
      console.error('Failed to upload media:', error);
      alert('கோப்பு பதிவேற்றுவதில் பிழை ஏற்பட்டது');
    } finally {
      setUploading(false);
    }
  };

  const deleteMedia = async (mediaId) => {
    if (!window.confirm('இந்த மீடியா கோப்பை நிச்சயமாக நீக்க வேண்டுமா?')) {
      return;
    }

    try {
      await axios.delete(`${API}/media/${mediaId}`, {
        headers: getAuthHeaders()
      });
      setMedia(media.filter(m => m.id !== mediaId));
    } catch (error) {
      console.error('Failed to delete media:', error);
      alert('மீடியா கோப்பை நீக்குவதில் பிழை ஏற்பட்டது');
    }
  };

  const resetUploadForm = () => {
    setSelectedFile(null);
    setUploadData({
      alt_text: '',
      caption: ''
    });
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const formatFileSize = (bytes) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
  };

  const getFileIcon = (fileType) => {
    if (fileType?.startsWith('image/')) {
      return <ImageIcon className="h-5 w-5 text-blue-600" />;
    }
    return <FileText className="h-5 w-5 text-gray-600" />;
  };

  const copyUrl = (url) => {
    navigator.clipboard.writeText(`${BACKEND_URL}${url}`);
    alert('URL நகலெடுக்கப்பட்டது!');
  };

  if (loading) {
    return (
      <div className="space-y-6">
        <h1 className="text-2xl font-bold text-gray-900">மீடியா</h1>
        <div className="animate-pulse grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
          {[...Array(8)].map((_, i) => (
            <div key={i} className="bg-gray-200 h-48 rounded"></div>
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-gray-900">மீடியா</h1>
        <Dialog open={showUploadDialog} onOpenChange={setShowUploadDialog}>
          <DialogTrigger asChild>
            <Button 
              className="bg-orange-600 hover:bg-orange-700"
              onClick={resetUploadForm}
            >
              <Plus className="mr-2 h-4 w-4" />
              பதிவேற்று
            </Button>
          </DialogTrigger>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>மீடியா பதிவேற்று</DialogTitle>
            </DialogHeader>
            <form onSubmit={handleUpload} className="space-y-4">
              <div>
                <Label htmlFor="file">கோப்பு தேர்ந்தெடு</Label>
                <Input
                  ref={fileInputRef}
                  id="file"
                  type="file"
                  onChange={handleFileSelect}
                  accept="image/*,video/*,audio/*,.pdf,.doc,.docx"
                  required
                />
                {selectedFile && (
                  <p className="text-sm text-gray-600 mt-1">
                    தேர்ந்தெடுக்கப்பட்டது: {selectedFile.name} ({formatFileSize(selectedFile.size)})
                  </p>
                )}
              </div>
              
              <div>
                <Label htmlFor="alt_text">Alt Text</Label>
                <Input
                  id="alt_text"
                  value={uploadData.alt_text}
                  onChange={(e) => setUploadData({...uploadData, alt_text: e.target.value})}
                  placeholder="படத்தின் விளக்கம்"
                />
              </div>
              
              <div>
                <Label htmlFor="caption">Caption</Label>
                <Input
                  id="caption"
                  value={uploadData.caption}
                  onChange={(e) => setUploadData({...uploadData, caption: e.target.value})}
                  placeholder="படத்தின் தலைப்பு"
                />
              </div>
              
              <div className="flex justify-end space-x-2">
                <Button 
                  type="button" 
                  variant="outline"
                  onClick={() => setShowUploadDialog(false)}
                  disabled={uploading}
                >
                  ரத்து
                </Button>
                <Button 
                  type="submit" 
                  className="bg-orange-600 hover:bg-orange-700"
                  disabled={uploading}
                >
                  {uploading ? (
                    <>
                      <Upload className="mr-2 h-4 w-4 animate-spin" />
                      பதிவேற்றுகிறது...
                    </>
                  ) : (
                    <>
                      <Upload className="mr-2 h-4 w-4" />
                      பதிவேற்று
                    </>
                  )}
                </Button>
              </div>
            </form>
          </DialogContent>
        </Dialog>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>மீடியா கோப்புகள் ({media.length})</CardTitle>
        </CardHeader>
        <CardContent>
          {media.length === 0 ? (
            <div className="text-center py-8 text-gray-500">
              மீடியா கோப்புகள் எதுவும் கிடைக்கவில்லை
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
              {media.map((item) => (
                <Card key={item.id} className="overflow-hidden hover:shadow-lg transition-shadow">
                  <div className="aspect-square relative bg-gray-100">
                    {item.file_type?.startsWith('image/') ? (
                      <img
                        src={`${BACKEND_URL}${item.url}`}
                        alt={item.alt_text || item.original_name}
                        className="w-full h-full object-cover"
                      />
                    ) : (
                      <div className="w-full h-full flex items-center justify-center">
                        {getFileIcon(item.file_type)}
                      </div>
                    )}
                  </div>
                  
                  <CardContent className="p-3">
                    <h4 className="font-medium text-sm truncate mb-1">
                      {item.original_name}
                    </h4>
                    <p className="text-xs text-gray-500 mb-2">
                      {formatFileSize(item.file_size)}
                    </p>
                    
                    {item.alt_text && (
                      <p className="text-xs text-gray-600 mb-2 line-clamp-2">
                        {item.alt_text}
                      </p>
                    )}
                    
                    <div className="flex justify-between items-center">
                      <Button
                        variant="outline"
                        size="sm"
                        onClick={() => copyUrl(item.url)}
                      >
                        <Download className="h-3 w-3" />
                      </Button>
                      <Button
                        variant="outline"
                        size="sm"
                        className="text-red-600 hover:text-red-700"
                        onClick={() => deleteMedia(item.id)}
                      >
                        <Trash2 className="h-3 w-3" />
                      </Button>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
};

export default MediaManagement;