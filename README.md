# 📚 Library Management System (LMS)

A full-stack library management system that lets librarians manage a catalog of
books, authors, and genres, while members can browse the catalog, borrow/own
books, leave ratings & reviews, and receive periodic reading reminders.

The project is split into two independently-run pieces:

| Layer    | Tech                                                              | Location                          |
| -------- | ------------------------------------------------------------------ | ---------------------------------- |
| Backend  | Flask, SQLAlchemy (SQLite), Flask-JWT-Extended, Celery + Redis      | [`src/backend`](src/backend)       |
| Frontend | Vue 3, Vite, Pinia, Vue Router, Bootstrap 5, Chart.js, vee-validate | [`src/frontend/library-mgmt-ui`](src/frontend/library-mgmt-ui) |

## ✨ Features

- 🔐 **Auth** — JWT-based login/registration with role-based access (`User` / `Admin`).
- 📖 **Catalog** — books, authors, and genres with browsing & search.
- 🗂️ **Borrowing & ownership** — track which books a user currently has access to vs. owns.
- ⭐ **Ratings & reviews** for books.
- 🛠️ **Admin dashboard** — manage the catalog and view stats via Chart.js graphs.
- 🧾 **PDF export** (via `jspdf`) for reports/receipts.
- ⏰ **Background jobs** — Celery + Redis power a daily reminder (sent to Google Chat) nudging users to read.

## 🏗️ Architecture

```
LMS_Live/
├── src/
│   ├── backend/                  Flask REST API
│   │   ├── application/
│   │   │   ├── api/               Blueprints: books, genres, user_library, book_access, admin
│   │   │   ├── auth.py            JWT auth blueprint
│   │   │   ├── models.py          SQLAlchemy models
│   │   │   ├── tasks.py           Celery tasks
│   │   │   ├── daily_reminder.py  Google Chat reminder job
│   │   │   └── worker.py          Celery app factory
│   │   ├── config.py              Flask config (dev/prod)
│   │   ├── main.py                App entrypoint
│   │   └── requirements.txt
│   └── frontend/
│       └── library-mgmt-ui/       Vue 3 SPA (Vite)
└── README.md                     ← you are here
```

## ✅ Prerequisites

Make sure you have the following installed:

- **Python** 3.10+ and `pip`
- **Node.js** 18+ and `npm`
- **Redis** (used as the Celery broker/backend)

## 🚀 Getting Started

You'll run three things in parallel: the **Flask API**, a **Celery worker +
beat** (for scheduled reminders), and the **Vue dev server**. Open a separate
terminal for each.

### 1. Backend setup

```sh
cd src/backend

# create & activate a virtual environment
python3 -m venv .venv
. .venv/bin/activate

# install dependencies
pip install -r requirements.txt
```

Create a `src/backend/.env` file from the provided example and fill in your
own values (see [`.env.example`](src/backend/.env.example)):

```sh
cp .env.example .env
```

| Variable                  | Description                                          |
| -------------------------- | ----------------------------------------------------- |
| `GOOGLE_CHAT_WEBHOOK_URL` | Incoming webhook URL used by the daily reading reminder job. |

> The `.env` file is gitignored — never commit real secrets to the repo.

Run the Flask app:

```sh
python3 main.py
```

The API will be available at `http://127.0.0.1:5000`.

### 2. Background jobs (Celery + Redis)

In separate terminals (with the virtualenv activated):

```sh
# start Redis (broker/backend for Celery)
redis-server
```

```sh
# start the Celery worker
celery -A main:celery_app worker --loglevel=info
```

```sh
# start Celery beat (schedules the daily reminder task)
celery -A main:celery_app beat --loglevel=info
```

### 3. Frontend setup

```sh
cd src/frontend/library-mgmt-ui

npm install
```

Configure the API base URL in `src/frontend/library-mgmt-ui/.env`:

```sh
VITE_API_URL=http://127.0.0.1:5000
```

Run the dev server:

```sh
npm run dev
```

The app will be available at the URL Vite prints (typically `http://localhost:5173`).

## 📦 Production build (frontend)

```sh
cd src/frontend/library-mgmt-ui
npm run build      # outputs to dist/
npm run preview    # preview the production build locally
```

## 🧹 Linting & formatting (frontend)

```sh
npm run lint     # ESLint, with --fix
npm run format   # Prettier
```

## 📚 Further reading

- [Backend setup notes](src/backend/Readme.md)
- [Frontend setup notes](src/frontend/library-mgmt-ui/README.md)
