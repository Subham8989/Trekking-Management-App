import { createRouter, createWebHistory } from "vue-router";

import HomeView from "@/views/HomeView.vue";
import LoginView from "@/views/LoginView.vue";
import RegisterView from "@/views/RegisterView.vue";
import UserView from "@/views/UserView.vue";
import StaffView from "@/views/StaffView.vue";
import AdminView from "@/views/AdminView.vue";
import ErrorView from "@/errors/ErrorView.vue";
import StaffRegistrationView from "@/views/StaffRegistrationView.vue";
import TrekRegistrationView from "@/views/TrekRegistrationView.vue";
import AllTreksView from "@/views/AllTreksView.vue";
import AllStaffsView from "@/views/AllStaffsView.vue";
import AllUsersView from "@/views/AllUsersView.vue";
import TrekBookingView from "@/views/TrekBookingView.vue";
import BookingConfirmationView from "@/views/BookingConfirmationView.vue";
import UserBookingHistoryView from "@/views/UserBookingHistoryView.vue";
import ManageTreksForStaffs from "@/views/ManageTreksForStaffs.vue";
import EditTreksForStaffs from "@/views/EditTreksForStaffs.vue";
import TrekUsersView from "@/views/TrekUsersView.vue";
import EditTreksForAdmins from "@/views/EditTreksForAdmins.vue";
import AdminDashboardView from "@/views/AdminDashboardView.vue";

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/",
      name: "home",
      component: HomeView,
    },
    {
      path: "/login",
      name: "login",
      component: LoginView,
    },
    {
      path: "/register",
      name: "register",
      component: RegisterView,
    },
    {
      path: "/user-dashboard",
      name: "user-dashboard",
      component: UserView,
      meta: {
        requiresAuth: true,
        role: "user",
      },
    },
    {
      path: "/staff-dashboard",
      name: "staff-dashboard",
      component: StaffView,
      meta: {
        requiresAuth: true,
        role: "staff",
      },
    },
    {
      path: "/admin-dashboard",
      name: "admin-dashboard",
      component: AdminDashboardView,
      meta: {
        requiresAuth: true,
        role: "admin",
      },
    },
    {
      path: "/staff-registration",
      name: "staff-registration",
      component: StaffRegistrationView,
      meta: {
        requiresAuth: true,
        role: "admin",
      },
    },
    {
      path: "/trek-registration",
      name: "trek-registration",
      component: TrekRegistrationView,
      meta: {
        requiresAuth: true,
        role: "admin",
      },
    },
    {
      path: "/all-treks",
      name: "all-treks",
      component: AllTreksView,
      meta: {
        requiresAuth: true,
        role: "admin",
      },
    },
    {
      path: "/all-staffs",
      name: "all-staffs",
      component: AllStaffsView,
      meta: {
        requiresAuth: true,
        role: "admin",
      },
    },
    {
      path: "/all-users",
      name: "all-users",
      component: AllUsersView,
      meta: {
        requiresAuth: true,
        role: "admin",
      },
    },
    {
      path: "/trek-booking",
      name: "trek-booking",
      component: TrekBookingView,
      meta: {
        requiresAuth: true,
        role: "user",
      },
    },
    {
      path: "/booking-confirmation",
      name: "booking-confirmation",
      component: BookingConfirmationView,
      meta: {
        requiresAuth: true,
        role: "user",
      },
    },
    {
      path: "/user-booking-history",
      name: "user-booking-history",
      component: UserBookingHistoryView,
      meta: {
        requiresAuth: true,
        role: "user",
      },
    },
    {
      path: "/manage-treks-for-staffs",
      name: "manage-treks-for-staffs",
      component: ManageTreksForStaffs,
      meta: {
        requiresAuth: true,
        role: "staff",
      },
    },
    {
      path: "/edit-treks-for-staffs",
      name: "edit-treks-for-staffs",
      component: EditTreksForStaffs,
      meta: {
        requiresAuth: true,
        role: "staff",
      },
    },
    {
      path: "/edit-treks-for-admins",
      name: "edit-treks-for-admins",
      component: EditTreksForAdmins,
      meta: {
        requiresAuth: true,
        role: "admin",
      },
    },
    {
      path: "/trek-users",
      name: "trek-users",
      component: TrekUsersView,
      meta: {
        requiresAuth: true,
        role: "staff"
      }
    },
    {
      path: "/400",
      name: "400",
      component: ErrorView,
      props: {
        code: 400,
        title: "Bad Request",
        message: "The server couldn't understand your request. Please check your input and try again.",
      },
    },
    {
      path: "/401",
      name: "401",
      component: ErrorView,
      props: {
        code: 401,
        title: "Unauthorized",
        message: "You need to log in before accessing this page.",
      },
    },
    {
      path: "/403",
      name: "403",
      component: ErrorView,
      props: {
        code: 403,
        title: "Forbidden",
        message: "You don't have permission to access this resource.",
      },
    },
    {
      path: "/404",
      name: "404",
      component: ErrorView,
      props: {
        code: 404,
        title: "Page Not Found",
        message: "The page you're looking for doesn't exist or may have been moved.",
      },
    },
    {
      path: "/409",
      name: "409",
      component: ErrorView,
      props: {
        code: 409,
        title: "Conflict",
        message: "The request couldn't be completed because of a conflict with the current state of the resource.",
      },
    },
    {
      path: "/500",
      name: "500",
      component: ErrorView,
      props: {
        code: 500,
        title: "Internal Server Error",
        message: "Something went wrong on our server. Please try again later.",
      },
    },
    {
      path: "/:pathMatch(.*)*",
      redirect: { name: "404" },
    },
  ],
});

router.beforeEach((to, from) => {
  let token = localStorage.getItem("token");
  let role = localStorage.getItem("role");
  let username = localStorage.getItem("username");

  if (to.meta.requiresAuth && !token) {
    return { name: "login" };
  }

  if (to.meta.role) {
    if (!username) {
      return { name: "login" };
    }
    if (to.meta.role !== role) {
      return { name: "403" };
    }
  }
  return true;
});

export default router;
