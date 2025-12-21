import React from 'react';
import '../styles/Navbar.css';

function Navbar() {
  return (
    <nav className="navbar">
      <div className="navbar-left">
        <span className="navbar-title">To-Do</span>
      </div>

      <div className="navbar-right">
        <a href="/login" className="nav-link">Login</a>
        <a href="/register" className="nav-link">Register</a>
      </div>
    </nav>
  );
}

export default Navbar;
