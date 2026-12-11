# Student Management System - Integrated Fullstack Project

A complete, unified Full-Stack Student Management System featuring a Node.js + Express + MongoDB REST API backend serving a modern responsive Vanilla HTML/CSS/JS frontend application.

## 🚀 Key Integration Features

- **Unified Server Deployment**: Single command (`npm start`) runs both the REST API endpoints and serves the frontend web app on `http://localhost:5000`.
- **JWT API Authentication**: Secure Admin Login issuing JWT tokens stored in browser LocalStorage and transmitted via HTTP Authorization Bearer headers.
- **Live Database CRUD**: Real-time MongoDB synchronization for Student registration, profile updates, record deletions, and live search filtering.
- **Attendance & Marks Integration**: API controllers and schemas for recording daily attendance and academic performance grades.
- **Auto-Seeding**: Automatic instantiation of default admin (`admin@university.edu` / `admin123`) and initial sample student records upon initial database connection.

## 📁 Integrated Architecture

```
Student Management System Fullstack/
├── config/
│   └── db.js            # MongoDB Connection Setup
├── controllers/
│   ├── authController.js       # Admin Login / Register Logic
│   ├── studentController.js    # Student CRUD & Search Business Logic
│   ├── attendanceController.js # Attendance Logic
│   └── marksController.js      # Marks Logic
├── middleware/
│   ├── authMiddleware.js       # JWT Authorization Guard
│   └── errorMiddleware.js      # Global Error Handler
├── models/
│   ├── Admin.js          # Admin Schema (Bcrypt password hashing)
│   ├── Student.js        # Student Schema
│   ├── Attendance.js     # Attendance Schema
│   └── Marks.js          # Marks Schema
├── public/               # Static Frontend Assets
│   ├── index.html        # Entry Routing Page
│   ├── login.html        # Login Page
│   ├── dashboard.html    # Dashboard Overview
│   ├── students.html     # Student Directory & Management Form
│   ├── courses.html      # Course Modules
│   ├── attendance.html   # Daily Attendance Tracker
│   ├── details.html      # Detailed Student Profile View
│   ├── about.html        # Project Information
│   ├── css/
│   │   └── style.css     # Responsive Royal Blue Theme CSS
│   └── js/
│       └── script.js     # Async API Fetch Engine
├── routes/
│   ├── authRoutes.js       # Auth Routes (/api/auth)
│   ├── studentRoutes.js    # Student Routes (/api/students)
│   ├── attendanceRoutes.js # Attendance Routes (/api/attendance)
│   └── marksRoutes.js      # Marks Routes (/api/marks)
├── .env                  # Environment Variables
├── package.json          # Package Dependencies
├── server.js             # Unified Express Server Entry Point
└── README.md             # Documentation
```

## 🛠️ Quick Start

1. Install dependencies:
   ```bash
   npm install
   ```
2. Ensure MongoDB is running locally (`mongodb://127.0.0.1:27017/student_management_db`).
3. Launch fullstack server:
   ```bash
   npm start
   ```
4. Open **`http://localhost:5000`** in your browser!

## 🔑 Login Credentials (Auto-seeded)
- **Email:** `admin@university.edu`
- **Password:** `admin123`
