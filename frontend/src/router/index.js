import { createRouter, createWebHashHistory } from "vue-router";
import demo from "../components/demo.vue";
import show from "../components/show.vue";
import main from "../components/main.vue";
const routes = [
  { path: "/", component: main },
  { path: "/show", component: show },
  { path: "/demo", component: demo },
];
const router = createRouter({
  history: createWebHashHistory(),
  routes: routes,
});
router.beforeEach((to, from, next) => {
  next();
});
export default router;
