import React, { useEffect, useState } from 'react';
import api from '../services/api';

const Dashboard = ({ onLogout }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {

        const timer = setTimeout(() => {
            setLoading(false);
        }, 500);

        return () => clearTimeout(timer);
    }, []);

    return (
        <div className="dashboard-container">
            <header className="dashboard-header">
                <div>
                    <h1>Welcome Dashboard</h1>
                    <p>Manage your account and view your statistics</p>
                </div>
                <button className="btn" style={{ width: 'auto', padding: '10px 20px' }} onClick={onLogout}>
                    Logout
                </button>
            </header>

            {loading ? (
                <div style={{ textAlign: 'center', marginTop: '50px' }}>Loading your dashboard...</div>
            ) : (
                <div className="stats-grid">
                    <div className="stat-card glass">
                        <div className="stat-title">Current Status</div>
                        <div className="stat-value" style={{ color: '#10b981' }}>Active</div>
                    </div>
                    <div className="stat-card glass">
                        <div className="stat-title">Security</div>
                        <div className="stat-value">JWT HS256</div>
                    </div>
                    <div className="stat-card glass">
                        <div className="stat-title">Database</div>
                        <div className="stat-value">PostgreSQL</div>
                    </div>
                </div>
            )}

            <div className="glass" style={{ padding: '30px', marginTop: '20px' }}>
                <h3>Project Integrity</h3>
                <p style={{ marginTop: '15px' }}>
                    This system uses a modular FastAPI backend with direct PostgreSQL connection and a React/Vite frontend.
                    The authentication flow is secured with JWT tokens and bcrypt password hashing.
                </p>
            </div>
        </div>
    );
};

export default Dashboard;
