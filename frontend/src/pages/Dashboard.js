import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import api from '../services/api';

const Dashboard = () => {
    const navigate = useNavigate();
    const [tasks, setTasks] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState('');
    const username = localStorage.getItem('username');

    useEffect(() => {
        fetchTasks();
    }, []);

    const fetchTasks = async () => {
        try {
            const response = await api.get('/tasks/');
            setTasks(response.data);
            setLoading(false);
        } catch (err) {
            setError('Failed to fetch tasks');
            setLoading(false);
        }
    };

    const handleDelete = async (taskId) => {
        if (window.confirm('Are you sure you want to delete this task?')) {
            try {
                await api.delete(`/tasks/${taskId}/`);
                setTasks(tasks.filter(task => task.id !== taskId));
            } catch (err) {
                alert('Failed to delete task');
            }
        }
    };

    const handleLogout = () => {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('username');
        navigate('/login');
    };

    const getStatusClass = (status) => {
        switch (status) {
            case 'Completed':
                return 'status-completed';
            case 'In Progress':
                return 'status-in-progress';
            case 'Pending':
                return 'status-pending';
            default:
                return '';
        }
    };

    if (loading) {
        return <div className="loading">Loading tasks...</div>;
    }

    return (
        <div className="dashboard-container">
            <div className="dashboard-header">
                <h1>Task Dashboard</h1>
                <div className="header-actions">
                    <span className="username">Welcome, {username}!</span>
                    <button onClick={handleLogout} className="btn btn-secondary">
                        Logout
                    </button>
                </div>
            </div>

            <div className="dashboard-content">
                <div className="actions-bar">
                    <Link to="/add-task" className="btn btn-primary">
                        Add New Task
                    </Link>
                </div>

                {error && <div className="error-message">{error}</div>}

                {tasks.length === 0 ? (
                    <div className="no-tasks">
                        <p>No tasks yet. Create your first task!</p>
                    </div>
                ) : (
                    <div className="tasks-grid">
                        {tasks.map((task) => (
                            <div key={task.id} className="task-card">
                                <div className="task-header">
                                    <h3>{task.title}</h3>
                                    <span className={`status-badge ${getStatusClass(task.status)}`}>
                                        {task.status}
                                    </span>
                                </div>
                                <p className="task-description">{task.description}</p>
                                <div className="task-meta">
                                    <small>Created: {new Date(task.created_at).toLocaleDateString()}</small>
                                    <small>Updated: {new Date(task.updated_at).toLocaleDateString()}</small>
                                </div>
                                <div className="task-actions">
                                    <Link to={`/edit-task/${task.id}`} className="btn btn-small btn-primary">
                                        Edit
                                    </Link>
                                    <button
                                        onClick={() => handleDelete(task.id)}
                                        className="btn btn-small btn-danger"
                                    >
                                        Delete
                                    </button>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
};

export default Dashboard;
