import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import './App.css';
import Home from './pages/Home';
import ProductDetails from './pages/ProductDetails';
import UserDashboard from './pages/UserDashboard';
import Recommendations from './pages/Recommendations';

function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Initialize app and check for logged-in user
    const checkUser = () => {
      setLoading(false);
    };
    checkUser();
  }, []);

  if (loading) {
    return <div className="loading">Loading...</div>;
  }

  return (
    <Router>
      <div className="App">
        <header className="app-header">
          <h1>Online Retail Recommendation System</h1>
          <nav>
            <a href="/">Home</a>
            <a href="/recommendations">Recommendations</a>
            <a href="/dashboard">Dashboard</a>
          </nav>
        </header>
        
        <main className="app-main">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/product/:id" element={<ProductDetails />} />
            <Route path="/recommendations" element={<Recommendations />} />
            <Route path="/dashboard" element={<UserDashboard />} />
          </Routes>
        </main>
        
        <footer className="app-footer">
          <p>&copy; 2024 Online Retail Recommendation System. All rights reserved.</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
