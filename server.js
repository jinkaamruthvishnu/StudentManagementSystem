const express = require('express');
const cors = require('cors');
const path = require('path');
const dotenv = require('dotenv');
const mongoose = require('mongoose');
const connectDB = require('./config/db');
const { errorHandler } = require('./middleware/errorMiddleware');
const Admin = require('./models/Admin');

dotenv.config();

const app = express();

app.use(cors());
app.use(express.json());

// Serve static frontend files from 'public' directory
app.use(express.static(path.join(__dirname, 'public')));

// REST API Routes
app.use('/api/auth', require('./routes/authRoutes'));
app.use('/api/students', require('./routes/studentRoutes'));
app.use('/api/attendance', require('./routes/attendanceRoutes'));
app.use('/api/marks', require('./routes/marksRoutes'));

// Fallback for Frontend Single Page Navigation
app.get('*', (req, res, next) => {
  if (req.url.startsWith('/api')) return next();
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

app.use(errorHandler);

const seedAdmin = async () => {
  if (mongoose.connection.readyState !== 1) {
    console.log('[Seed] MongoDB offline - using built-in sample students & marks in memory');
    return;
  }
  try {
    const count = await Admin.countDocuments();
    if (count === 0) {
      await Admin.create({
        name: 'System Administrator',
        email: 'admin@university.edu',
        password: 'admin123'
      });
      console.log('[Seed] Default Admin Created: admin@university.edu / admin123');
    }
  } catch (err) {
    console.error('[Seed Error]', err.message);
  }
};

const PORT = process.env.PORT || 5000;

app.listen(PORT, async () => {
  console.log(`[Fullstack Server] Running on http://localhost:${PORT}`);
  await connectDB();
  await seedAdmin();
});
