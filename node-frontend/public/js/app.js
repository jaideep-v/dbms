// ===== API Helper =====
async function api(url, options = {}) {
  const defaults = {
    headers: { 'Content-Type': 'application/json' }
  };
  const config = { ...defaults, ...options };
  if (options.headers) {
    config.headers = { ...defaults.headers, ...options.headers };
  }
  const response = await fetch(url, config);
  try {
    return await response.json();
  } catch {
    return { error: 'Invalid response from server' };
  }
}

// ===== Auth Helpers =====
function getUser() {
  try {
    return JSON.parse(localStorage.getItem('user'));
  } catch {
    return null;
  }
}

function requireAuth() {
  if (!getUser()) {
    window.location.href = '/login';
  }
}

function logout() {
  localStorage.removeItem('user');
  window.location.href = '/login';
}

// ===== UI Helpers =====
function updateUserDisplay() {
  const user = getUser();
  if (!user) return;

  const nameEl = document.getElementById('user-display-name');
  const avatarEl = document.getElementById('user-avatar-initials');

  if (nameEl) {
    const displayName = user.first_name && user.last_name
      ? `${user.first_name} ${user.last_name}`
      : user.username;
    nameEl.textContent = displayName;
  }

  if (avatarEl) {
    const initials = user.first_name && user.last_name
      ? user.first_name[0] + user.last_name[0]
      : user.username.substring(0, 2).toUpperCase();
    avatarEl.textContent = initials;
  }
}

function toggleDropdown() {
  const menu = document.getElementById('user-dropdown-menu');
  menu.classList.toggle('open');
}

// Close dropdown on click outside
document.addEventListener('click', function(e) {
  const dropdown = document.querySelector('.user-dropdown');
  const menu = document.getElementById('user-dropdown-menu');
  if (dropdown && menu && !dropdown.contains(e.target)) {
    menu.classList.remove('open');
  }
});

// ===== Date Formatting =====
function formatDate(dateStr) {
  if (!dateStr) return 'N/A';
  return new Date(dateStr).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  });
}

function formatTime(dateStr) {
  if (!dateStr) return '--';
  return new Date(dateStr).toLocaleTimeString('en-US', {
    hour: '2-digit',
    minute: '2-digit'
  });
}

function formatCurrency(amount) {
  return '$' + parseFloat(amount || 0).toLocaleString();
}
