# FoodTracker

FoodTracker is a Django-based web application for tracking meals, managing food products, and monitoring user activity.

The project includes a role-based access system and is structured into separate applications for authentication, core functionality, and product management.

---

## Features

* user registration and authentication
* role-based access control (User / Admin)
* user profile page
* dashboard page
* activity page
* meal creation (basic implementation)
* admin panel for managing users
* admin panel for managing products

---

## Roles and Permissions

### User

Regular users have access to:

* `/main/dashboard/`
* `/main/activity/`
* `/main/create_meal/`
* `/profile/`

Users do not have access to admin functionality.

---

### Admin

Administrators are assigned via the **AppAdmins** group.

Admins have full access, including:

#### User management:

* `/admin-panel/users/`
* `/admin-panel/users/<user_id>/`

#### Product management:

* `/food/admin-panel/products/`
* `/food/admin-panel/products/<product_id>/`

---

## Routes

### Authentication

* `/login/` — login
* `/register/` — registration
* `/logout/` — logout

---

### User area

* `/profile/` — user profile
* `/main/dashboard/` — dashboard
* `/main/activity/` — activity
* `/main/create_meal/` — create meal

---

### Admin panel

#### Users:

* `/admin-panel/users/`
* `/admin-panel/users/<user_id>/`

#### Products:

* `/food/admin-panel/products/`
* `/food/admin-panel/products/<product_id>/`

---

## Navigation

The project currently does not include UI navigation (buttons or menus).
All pages should be accessed directly via URL.

---

## Project Structure

* `user` — authentication, roles, profile
* `main` — core user functionality
* `food` — product management

---

## Running the Project

After starting the development server, the application is available at:

```
http://127.0.0.1:8000/
```

Example routes:

* [http://127.0.0.1:8000/login/](http://127.0.0.1:8000/login/)
* [http://127.0.0.1:8000/main/dashboard/](http://127.0.0.1:8000/main/dashboard/)
* [http://127.0.0.1:8000/admin-panel/users/](http://127.0.0.1:8000/admin-panel/users/)
* [http://127.0.0.1:8000/food/admin-panel/products/](http://127.0.0.1:8000/food/admin-panel/products/)

---
