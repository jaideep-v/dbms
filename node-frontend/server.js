const express = require('express');
const path = require('path');
const { createProxyMiddleware } = require('http-proxy-middleware');

const app = express();
const PORT = 5000;
const API_URL = 'http://localhost:8000';

// View engine
app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

// Static files
app.use('/public', express.static(path.join(__dirname, 'public')));

// Proxy API requests to FastAPI backend
app.use('/api', createProxyMiddleware({
  target: API_URL,
  changeOrigin: true,
}));

// Pages
app.get('/', (req, res) => res.render('login'));
app.get('/login', (req, res) => res.render('login'));
app.get('/register', (req, res) => res.render('register'));
app.get('/admin-login', (req, res) => res.render('admin-login'));
app.get('/dashboard', (req, res) => res.render('dashboard'));
app.get('/bookings', (req, res) => res.render('bookings'));
app.get('/schedule', (req, res) => res.render('schedule'));
app.get('/flight-tracking', (req, res) => res.render('flight-tracking'));
app.get('/payments', (req, res) => res.render('payments'));

app.listen(PORT, () => {
  console.log(`Skytix Frontend running at http://localhost:${PORT}`);
  console.log(`API proxied to ${API_URL}`);
});
