import { createRouter, createWebHistory } from 'vue-router';
import { useAuthStore } from '../stores/auth';

const router = createRouter({
    history: createWebHistory(import.meta.env.BASE_URL),
    routes: [
        {
            path: '/',
            name: 'home',
            component: () => import('../views/HomeView.vue'),
            meta: { requiresAuth: true }
        },
        {
            path: '/login',
            name: 'login',
            component: () => import('../views/LoginView.vue')
        },
        {
            path: '/auth/callback',
            name: 'auth-callback',
            component: () => import('../views/AuthCallback.vue')
        },
        {
            path: '/auth/success',
            name: 'auth-success',
            component: () => import('../views/AuthSuccess.vue')
        },
        // Placeholder routes for now
        { path: '/audio', name: 'audio', component: () => import('../views/AudioView.vue'), meta: { requiresAuth: true } },
        { path: '/notes', name: 'notes', component: () => import('../views/NotesView.vue'), meta: { requiresAuth: true } },
        { path: '/calendar', name: 'calendar', component: () => import('../views/CalendarView.vue'), meta: { requiresAuth: true } },
        { path: '/tasks', name: 'tasks', component: () => import('../views/TasksView.vue'), meta: { requiresAuth: true } },
        { path: '/drive', name: 'drive', component: () => import('../views/DriveView.vue'), meta: { requiresAuth: true } },
    ]
});

router.beforeEach((to, from, next) => {
    const authStore = useAuthStore();
    console.log('Router Guard:', {
        path: to.path,
        requiresAuth: to.meta.requiresAuth,
        isAuthenticated: authStore.isAuthenticated,
        token: authStore.token
    });

    if (to.meta.requiresAuth && !authStore.isAuthenticated) {
        console.warn('Redirecting to login because not authenticated');
        next({ name: 'login' });
    } else {
        next();
    }
});

export default router;
