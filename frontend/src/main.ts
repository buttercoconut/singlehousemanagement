"""Main entry point for the Vite + Vue 3 application.

This file sets up the router, Pinia store, and mounts the root
component.
"""

import { createApp } from 'vue';
import { createPinia } from 'pinia';
import { createRouter, createWebHistory } from 'vue-router';
import App from './App.vue';
import ContractCreate from './components/ContractCreate.vue';

const routes = [
  { path: '/', redirect: '/contracts' },
  { path: '/contracts', component: { template: '<div>Contracts List (placeholder)</div>' } },
  { path: '/contracts/new', component: ContractCreate },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

const app = createApp(App);
app.use(createPinia());
app.use(router);
app.mount('#app');
