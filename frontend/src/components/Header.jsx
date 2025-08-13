import React from 'react';
import { Search, Menu, Globe, Users } from 'lucide-react';
import { Button } from './ui/button';

const Header = () => {
  return (
    <div className="w-full">
      {/* Top Header Bar */}
      <div className="bg-gradient-to-r from-orange-500 to-orange-600 text-white py-3 px-4">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <h1 className="text-2xl font-bold tracking-wide">விழித்திரைநியூஸ்</h1>
            <div className="hidden md:flex items-center space-x-2 text-sm">
              <Users className="h-4 w-4" />
              <span>இலங்கை தமிழ் சினிமா செய்திகள்</span>
            </div>
          </div>
          
          <div className="flex items-center space-x-4">
            <div className="hidden md:flex items-center space-x-3 text-sm">
              <Globe className="h-4 w-4" />
              <span>இலங்கை</span>
              <span>|</span>
              <span>மலேசியா</span>
              <span>|</span>
              <span>சிங்கப்பூர்</span>
              <span>|</span>
              <span>கனடா</span>
            </div>
            
            <div className="flex items-center space-x-2">
              <Button variant="ghost" size="sm" className="text-white hover:bg-white/20">
                <Search className="h-4 w-4" />
              </Button>
              <Button variant="ghost" size="sm" className="text-white hover:bg-white/20 md:hidden">
                <Menu className="h-4 w-4" />
              </Button>
            </div>
          </div>
        </div>
      </div>

      {/* Navigation Bar */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4">
          <nav className="flex items-center space-x-8 py-3 overflow-x-auto">
            <a href="/" className="flex items-center px-3 py-2 text-orange-600 font-medium border-b-2 border-orange-600 whitespace-nowrap">
              முகப்பு
            </a>
            <a href="/cinema" className="flex items-center px-3 py-2 text-gray-700 hover:text-orange-600 transition-colors whitespace-nowrap">
              சினிமா
            </a>
            <a href="/reviews" className="flex items-center px-3 py-2 text-gray-700 hover:text-orange-600 transition-colors whitespace-nowrap">
              விமர்சனம்
            </a>
            <a href="/celebrities" className="flex items-center px-3 py-2 text-gray-700 hover:text-orange-600 transition-colors whitespace-nowrap">
              நட்சத்திரங்கள்
            </a>
            <a href="/box-office" className="flex items-center px-3 py-2 text-gray-700 hover:text-orange-600 transition-colors whitespace-nowrap">
              பாக்ஸ் ஆபிஸ்
            </a>
            <a href="/interviews" className="flex items-center px-3 py-2 text-gray-700 hover:text-orange-600 transition-colors whitespace-nowrap">
              நேர்காணல்
            </a>
            <a href="/trailers" className="flex items-center px-3 py-2 text-gray-700 hover:text-orange-600 transition-colors whitespace-nowrap">
              டிரெய்லர்
            </a>
            <a href="/upcoming" className="flex items-center px-3 py-2 text-gray-700 hover:text-orange-600 transition-colors whitespace-nowrap">
              வரவிருக்கும்
            </a>
          </nav>
        </div>
      </div>
    </div>
  );
};

export default Header;