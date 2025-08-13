import React from "react";
import "./App.css";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import HomePage from "./components/HomePage";

function App() {
  return (
    <div className="App">
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/cinema" element={<HomePage />} />
          <Route path="/reviews" element={<HomePage />} />
          <Route path="/celebrities" element={<HomePage />} />
          <Route path="/box-office" element={<HomePage />} />
          <Route path="/interviews" element={<HomePage />} />
          <Route path="/trailers" element={<HomePage />} />
          <Route path="/upcoming" element={<HomePage />} />
        </Routes>
      </BrowserRouter>
    </div>
  );
}

export default App;