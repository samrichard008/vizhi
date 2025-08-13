import React from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import { AuthProvider } from "./contexts/AuthContext";
import HomePage from "./components/HomePage";
import AdminRoutes from "./components/admin/AdminRoutes";

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <AuthProvider>
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/cinema" element={<HomePage />} />
            <Route path="/reviews" element={<HomePage />} />
            <Route path="/celebrities" element={<HomePage />} />
            <Route path="/box-office" element={<HomePage />} />
            <Route path="/interviews" element={<HomePage />} />
            <Route path="/trailers" element={<HomePage />} />
            <Route path="/upcoming" element={<HomePage />} />
            <Route path="/admin/*" element={<AdminRoutes />} />
          </Routes>
        </AuthProvider>
      </BrowserRouter>
    </div>
  );
}

export default App;