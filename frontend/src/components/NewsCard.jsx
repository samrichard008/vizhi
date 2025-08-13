import React from 'react';
import { Clock, User } from 'lucide-react';
import { Card, CardContent, CardHeader } from './ui/card';
import { Badge } from './ui/badge';

const NewsCard = ({ news, featured = false }) => {
  if (featured) {
    return (
      <Card className="overflow-hidden group cursor-pointer hover:shadow-lg transition-all duration-300">
        <div className="relative">
          <img 
            src={news.image} 
            alt={news.title}
            className="w-full h-80 object-cover group-hover:scale-105 transition-transform duration-300"
          />
          <div className="absolute top-4 left-4">
            <Badge className="bg-red-600 hover:bg-red-700 text-white">
              {news.category}
            </Badge>
          </div>
          <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/80 to-transparent p-6">
            <h1 className="text-2xl font-bold text-white mb-2 leading-tight">
              {news.title}
            </h1>
            <p className="text-gray-200 text-sm mb-3 line-clamp-2">
              {news.subtitle}
            </p>
            <div className="flex items-center text-gray-300 text-xs space-x-4">
              <div className="flex items-center space-x-1">
                <User className="h-3 w-3" />
                <span>{news.author}</span>
              </div>
              <div className="flex items-center space-x-1">
                <Clock className="h-3 w-3" />
                <span>{news.publishedTime}</span>
              </div>
            </div>
          </div>
        </div>
      </Card>
    );
  }

  return (
    <Card className="overflow-hidden group cursor-pointer hover:shadow-md transition-all duration-300 mb-4">
      <div className="flex">
        <div className="w-32 h-24 flex-shrink-0">
          <img 
            src={news.image} 
            alt={news.title}
            className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
          />
        </div>
        <CardContent className="flex-1 p-3">
          <div className="flex items-start justify-between mb-2">
            <Badge variant="secondary" className="text-xs">
              {news.category}
            </Badge>
            <div className="flex items-center text-gray-500 text-xs">
              <Clock className="h-3 w-3 mr-1" />
              <span>{news.publishedTime}</span>
            </div>
          </div>
          <h3 className="font-semibold text-sm leading-tight mb-2 line-clamp-2 group-hover:text-orange-600 transition-colors">
            {news.title}
          </h3>
          <p className="text-gray-600 text-xs line-clamp-2">
            {news.excerpt}
          </p>
        </CardContent>
      </div>
    </Card>
  );
};

export default NewsCard;