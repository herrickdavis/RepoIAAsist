import { defineStore } from 'pinia';
import api from '../api/axios';

export const useAuthStore = defineStore('auth', {
    state: () => ({
        token: localStorage.getItem('auth_token') || null,
        user: JSON.parse(localStorage.getItem('user_info')) || null,
    }),
    getters: {
        isAuthenticated: (state) => !!state.token,
    },
    actions: {
        setToken(token) {
            console.log('AuthStore: Setting token', token ? 'Token exists' : 'No token');
            this.token = token;
            localStorage.setItem('auth_token', token);
        },
        setUser(user) {
            this.user = user;
            localStorage.setItem('user_info', JSON.stringify(user));
        },
        logout() {
            this.token = null;
            this.user = null;
            localStorage.removeItem('auth_token');
            localStorage.removeItem('user_info');
        },
        async loginWithGoogle() {
            try {
                const response = await api.get('/auth/google');
                window.location.href = response.data.url;
            } catch (error) {
                console.error('Error initiating Google login:', error);
            }
        },
        async handleCallback(code) {
            try {
                const response = await api.get(`/auth/google/callback?code=${code}`);
                // El backend devuelve { access_token, refresh_token, scopes }
                // Guardamos el access_token como nuestro token de sesión por ahora
                // OJO: Idealmente el backend debería dar un JWT propio, pero usaremos el de Google si es lo que hay.
                // Según la doc del backend: devuelve "intercambiar_codigo(code)" que retorna el json de credenciales.

                const data = response.data;
                this.setToken(data.access_token);

                // Podríamos intentar obtener info del usuario de Google con este token si el backend no la da
                // Por ahora lo dejamos así.
                return true;
            } catch (error) {
                console.error('Error handling callback:', error);
                return false;
            }
        }
    }
});
