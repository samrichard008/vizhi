import React from 'react';
import Header from './Header';
import NewsCard from './NewsCard';
import { featuredNews, latestNews, importantNews, movieReviews, upcomingMovies } from '../mockData';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Star, Calendar, TrendingUp } from 'lucide-react';

const HomePage = () => {
  return (
    <div className="min-h-screen bg-gray-50">
      <Header />
      
      <div className="max-w-7xl mx-auto px-4 py-6">
        {/* Featured News Section */}
        <div className="mb-8">
          {featuredNews.map(news => (
            <NewsCard key={news.id} news={news} featured={true} />
          ))}
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column - Latest News */}
          <div className="lg:col-span-1">
            <div className="bg-white rounded-lg shadow-sm p-4 mb-6">
              <div className="flex items-center mb-4 pb-2 border-b">
                <div className="w-1 h-6 bg-orange-500 mr-3"></div>
                <h2 className="text-lg font-bold text-gray-800">புதிய செய்திகள்</h2>
              </div>
              <div className="space-y-3">
                {latestNews.map(news => (
                  <NewsCard key={news.id} news={news} />
                ))}
              </div>
            </div>
          </div>

          {/* Right Column - Important News */}
          <div className="lg:col-span-1">
            <div className="bg-white rounded-lg shadow-sm p-4 mb-6">
              <div className="flex items-center mb-4 pb-2 border-b">
                <div className="w-1 h-6 bg-red-500 mr-3"></div>
                <h2 className="text-lg font-bold text-gray-800">முக்கிய செய்திகள்</h2>
              </div>
              <div className="space-y-3">
                {importantNews.map(news => (
                  <NewsCard key={news.id} news={news} />
                ))}
              </div>
            </div>
          </div>

          {/* Third Column - Reviews & Upcoming */}
          <div className="lg:col-span-1">
            {/* Movie Reviews */}
            <div className="bg-white rounded-lg shadow-sm p-4 mb-6">
              <div className="flex items-center mb-4 pb-2 border-b">
                <Star className="h-5 w-5 text-yellow-500 mr-2" />
                <h2 className="text-lg font-bold text-gray-800">படம் விமர்சனம்</h2>
              </div>
              <div className="space-y-4">
                {movieReviews.map(review => (
                  <Card key={review.id} className="overflow-hidden cursor-pointer hover:shadow-md transition-shadow">
                    <div className="flex">
                      <img 
                        src={review.image} 
                        alt={review.title}
                        className="w-20 h-16 object-cover flex-shrink-0"
                      />
                      <CardContent className="flex-1 p-3">
                        <div className="flex items-center justify-between mb-1">
                          <div className="flex items-center">
                            {[...Array(5)].map((_, i) => (
                              <Star 
                                key={i} 
                                className={`h-3 w-3 ${i < Math.floor(review.rating) ? 'text-yellow-500 fill-current' : 'text-gray-300'}`} 
                              />
                            ))}
                          </div>
                          <span className="text-xs text-orange-600 font-semibold">{review.rating}</span>
                        </div>
                        <h4 className="font-semibold text-sm mb-1 line-clamp-1">{review.title}</h4>
                        <p className="text-xs text-gray-600 line-clamp-2">{review.excerpt}</p>
                      </CardContent>
                    </div>
                  </Card>
                ))}
              </div>
            </div>

            {/* Upcoming Movies */}
            <div className="bg-white rounded-lg shadow-sm p-4">
              <div className="flex items-center mb-4 pb-2 border-b">
                <Calendar className="h-5 w-5 text-blue-500 mr-2" />
                <h2 className="text-lg font-bold text-gray-800">வரவிருக்கும் படங்கள்</h2>
              </div>
              <div className="space-y-4">
                {upcomingMovies.map(movie => (
                  <Card key={movie.id} className="overflow-hidden cursor-pointer hover:shadow-md transition-shadow">
                    <div className="flex">
                      <img 
                        src={movie.image} 
                        alt={movie.title}
                        className="w-20 h-16 object-cover flex-shrink-0"
                      />
                      <CardContent className="flex-1 p-3">
                        <h4 className="font-semibold text-sm mb-1">{movie.title}</h4>
                        <p className="text-xs text-gray-600 mb-1">இயக்குனர்: {movie.director}</p>
                        <p className="text-xs text-gray-600 mb-1">நடிகர்: {movie.actor}</p>
                        <div className="flex items-center justify-between">
                          <Badge variant="outline" className="text-xs">{movie.genre}</Badge>
                          <span className="text-xs text-orange-600 font-medium">{movie.releaseDate}</span>
                        </div>
                      </CardContent>
                    </div>
                  </Card>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Trending Section */}
        <div className="mt-8 bg-white rounded-lg shadow-sm p-4">
          <div className="flex items-center mb-4 pb-2 border-b">
            <TrendingUp className="h-5 w-5 text-green-500 mr-2" />
            <h2 className="text-lg font-bold text-gray-800">டிரெண்டிங் செய்திகள்</h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            {[...latestNews, ...importantNews.slice(0, 1)].map(news => (
              <Card key={`trending-${news.id}`} className="overflow-hidden cursor-pointer hover:shadow-md transition-shadow group">
                <div className="relative">
                  <img 
                    src={news.image} 
                    alt={news.title}
                    className="w-full h-32 object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                  <Badge className="absolute top-2 left-2 bg-red-600 text-white text-xs">
                    {news.category}
                  </Badge>
                </div>
                <CardContent className="p-3">
                  <h4 className="font-semibold text-sm mb-2 line-clamp-2 group-hover:text-orange-600 transition-colors">
                    {news.title}
                  </h4>
                  <p className="text-xs text-gray-600 line-clamp-2">{news.excerpt}</p>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default HomePage;