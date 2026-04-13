/* ══════════════════════════════════════════════════════════════
   SkyBook – Shared JavaScript Utilities
   ══════════════════════════════════════════════════════════════ */

function updateNav() {
    const user = JSON.parse(localStorage.getItem('user'));
    const role = localStorage.getItem('role');

    const loginBtn = document.getElementById('nav-login-btn');
    const registerBtn = document.getElementById('nav-register-btn');
    const dashboardBtn = document.getElementById('nav-dashboard-btn');
    const logoutBtn = document.getElementById('nav-logout-btn');

    if (user && role === 'customer') {
        if (loginBtn) loginBtn.style.display = 'none';
        if (registerBtn) registerBtn.style.display = 'none';
        if (dashboardBtn) {
            dashboardBtn.style.display = 'inline-flex';
            dashboardBtn.href = '/dashboard';
            dashboardBtn.textContent = user.first_name;
        }
        if (logoutBtn) {
            logoutBtn.style.display = 'inline-flex';
            logoutBtn.onclick = logout;
        }
    }
}

function logout() {
    localStorage.removeItem('user');
    localStorage.removeItem('role');
    window.location.href = '/';
}
