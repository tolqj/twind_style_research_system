import { createRouter, createWebHistory } from 'vue-router'
import Login from '../views/Login.vue'
import Dashboard from '../views/Dashboard.vue'
import Home from '../views/Home.vue'
import ProjectList from '../views/ProjectList.vue'
import PaperList from '../views/PaperList.vue'
import PatentList from '../views/PatentList.vue'
import AwardList from '../views/AwardList.vue'
import SoftwareList from '../views/SoftwareList.vue'
import Profile from '../views/Profile.vue'
import Settings from '../views/Settings.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: Login },
  {
    path: '/dashboard',
    component: Dashboard,
    redirect: '/dashboard/home',
    children: [
      { path: 'home', component: Home },
      { path: 'projects', component: ProjectList },
      { path: 'papers', component: PaperList },
      { path: 'patents', component: PatentList },
      { path: 'awards', component: AwardList },
      { path: 'softwares', component: SoftwareList },
      { path: 'profile', component: Profile },
      { path: 'settings', component: Settings }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
