const API_BASE_URL = 'http://localhost:8080/api';

const api = {
    async register(name, email, password) {
        const response = await fetch(`${API_BASE_URL}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name, email, password })
        });
        return response.json();
    },

    async login(email, password) {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        const data = await response.json();
        if (response.ok) {
            localStorage.setItem('studentId', data.studentId);
            localStorage.setItem('studentName', data.name);
        }
        return { ok: response.ok, data };
    },

    logout() {
        localStorage.removeItem('studentId');
        localStorage.removeItem('studentName');
        window.location.href = 'index.html';
    },

    async getCompanies() {
        const response = await fetch(`${API_BASE_URL}/companies`);
        return response.json();
    },

    async initData() {
        const response = await fetch(`${API_BASE_URL}/companies/init`, { method: 'POST' });
        await fetch(`${API_BASE_URL}/test/init`, { method: 'POST' });
        await fetch(`${API_BASE_URL}/schedule/init`, { method: 'POST' });
        return response.text();
    },

    async getSchedule() {
        const response = await fetch(`${API_BASE_URL}/schedule/tests`);
        return response.json();
    },

    async getQuestions() {
        const response = await fetch(`${API_BASE_URL}/test/questions`);
        return response.json();
    },

    async submitTest(answers) {
        const studentId = localStorage.getItem('studentId');
        const response = await fetch(`${API_BASE_URL}/test/submit`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ studentId, answers })
        });
        return response.json();
    },

    async getAnalytics() {
        const studentId = localStorage.getItem('studentId');
        const response = await fetch(`${API_BASE_URL}/analytics/${studentId}`);
        return response.json();
    },

    isLoggedIn() {
        return !!localStorage.getItem('studentId');
    }
};

// Auto-update UI based on auth state
document.addEventListener('DOMContentLoaded', () => {
    const authLinks = document.getElementById('auth-links');
    const userLinks = document.getElementById('user-links');
    const userNameDisplay = document.getElementById('user-name-display');

    if (api.isLoggedIn()) {
        if (authLinks) authLinks.classList.add('hidden');
        if (userLinks) userLinks.classList.remove('hidden');
        if (userNameDisplay) userNameDisplay.textContent = localStorage.getItem('studentName');
    } else {
        if (authLinks) authLinks.classList.remove('hidden');
        if (userLinks) userLinks.classList.add('hidden');
    }
});
