<div align="center">

# ✨ Weblog — Modern Persian Blog Platform

**A full-featured, RTL-first blogging platform built with Django**

*Professional design inspired by Smashing Magazine · Dark mode · Rich animations · Ticket support system*

![Python](https://img.shields.io/badge/Python-3.13+-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0-092E20?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-4169E1?logo=postgresql&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

---

## 📋 Table of Contents

- [Features](#-features)
- [Design System](#-design-system)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
- [Demo Data (seed_demo)](#-demo-data-seed_demo)
- [Project Structure](#-project-structure)
- [Apps Overview](#-apps-overview)
- [Default Credentials](#-default-credentials)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🚀 Features

### Content & Publishing
- 📝 **Rich blog posts** with featured images, excerpts, tags, and reading-time estimation
- 🗂️ **Hierarchical categories** (parent → child) with per-category listing pages
- 🏷️ **Colored tags** with dedicated tag pages and a tag cloud
- 🔍 **Full-text search**, yearly **archive**, **popular** & **recent** post feeds
- ✅ **Editorial workflow**: draft → pending → published / rejected, with a staff review queue

### Community
- 💬 **Comments** with moderation (active/inactive) for both guests and registered users
- 👤 **User profiles** with avatar, cover image, bio, social links, and live stats
- 🏆 **Author directory** ranked by activity
- 🔔 **In-app notifications** with unread counters

### Support
- 🎫 **Ticketing system** with priorities, statuses, and threaded staff/user replies
- 📊 **Staff dashboard** with content stats, pending-post approval, and latest tickets

### Experience
- 🌙 **Dark / light theme** with persisted preference
- 🎭 **Scroll-reveal animations**, animated counters, ripple buttons, glassmorphism header
- 📱 **Fully responsive** with a mobile navigation drawer
- 🌐 **RTL-first** layout, designed for Persian content

---

## 🎨 Design System

The frontend follows a design language inspired by **Smashing Magazine**:

| Token | Light | Dark |
|---|---|---|
| Primary | `#d33a2c` (signature red) | `#f26557` |
| Accent | `#ef4e23` (orange) | `#ff8a5c` |
| Background | `#faf7f4` (warm paper) | `#181514` (warm charcoal) |
| Headings | Weight 900, tight tracking | same |

Signature details:
- Post cards **tilt playfully on hover** (even cards tilt right, odd cards tilt left)
- Article links use a **thick red underline** that fills red on hover
- Primary buttons have a subtle **rotate-and-shine** hover effect
- A fixed ambient gradient backdrop gives every page gentle depth

All styles live in a single CSS custom-property–driven stylesheet (`static/css/style.css`) — retheme the entire site by editing one `:root` block.

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend | Django 6.0 (Python 3.13) |
| Database | PostgreSQL |
| Frontend | Server-rendered Django templates + vanilla CSS/JS (zero frameworks) |
| Media | Pillow for image handling |
| Markdown | `markdown` package (optional, graceful fallback) |

---

## ⚡ Getting Started

### 1. Prerequisites

- Python **3.13+**
- PostgreSQL **15+** (running locally on port `5432`)

### 2. Clone & install

```bash
git clone <your-repo-url> weblog
cd weblog

python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Create the database

```sql
CREATE DATABASE blog_db;
CREATE USER blog_admin WITH PASSWORD '123456789';
GRANT ALL PRIVILEGES ON DATABASE blog_db TO blog_admin;
```

> ⚙️ Connection settings live in `blog_project/settings.py` → `DATABASES`.
> **Change the password before deploying to production.**

### 4. Migrate & run

```bash
python manage.py migrate
python manage.py seed_demo   # optional: load rich demo content
python manage.py runserver
```

Open **http://127.0.0.1:8000** — you should see the homepage fully populated. 🎉

---

## 🌱 Demo Data (`seed_demo`)

A custom management command fills the database with realistic Persian demo content in seconds:

```bash
python manage.py seed_demo                          # sensible defaults
python manage.py seed_demo --posts 100 --users 20 --tickets 10
```

| Option | Default | Description |
|---|---|---|
| `--posts` | 48 | Number of blog posts to generate |
| `--users` | 10 | Number of demo users |
| `--tickets` | 10 | Number of support tickets |

What it creates:

- 👑 An admin superuser (`admin` / `admin1234`) if one doesn't exist
- 👥 Demo users with Persian names, bios, and locations (`user1`…`userN` / `demo1234`)
- 🗂️ 6 root categories + subcategories, 15 colored tags — all with **clean English slugs**
- 📝 Posts with Persian titles/content, SEO-friendly English slugs, weighted statuses (~70% published), randomized views, likes, and publish dates spread over 6 months
- 💬 Comments on published posts, tickets with staff/user reply threads, and notifications

> ♻️ **Idempotent**: safe to run multiple times — it never duplicates existing records.

---

## 📁 Project Structure

```
weblog/
├── blog_project/          # Project settings, root URLconf, context processors
├── blog/                  # Posts, tags, dashboard, search, archive
│   └── management/
│       └── commands/
│           └── seed_demo.py
├── accounts/              # Auth, profiles, notifications, user directory
├── categories/            # Hierarchical categories
├── comments/              # Comment submission & moderation
├── ticket/                # Support tickets & replies
├── templates/             # Base layout + all page templates
├── static/
│   ├── css/style.css      # The entire design system (CSS variables)
│   ├── js/main.js         # Theme toggle, reveal, counters, ripple, nav
│   └── images/            # Default avatar / cover / post placeholder
├── media/                 # User uploads (created at runtime)
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🧩 Apps Overview

| App | Responsibility | Highlights |
|---|---|---|
| **blog** | Core publishing | Post model with status workflow, reading time, view counter; staff dashboard; pending-post approval |
| **accounts** | Users & identity | Auto-created profiles (signals), notifications, ranked author list |
| **categories** | Taxonomy | Self-referencing parent/child tree, ordered listing |
| **comments** | Discussion | Guest + authenticated commenting, moderation flag |
| **ticket** | Support | Priorities, 4-stage status flow, threaded replies, close action |

---

## 🔐 Default Credentials

*(created by `seed_demo` — for local development only)*

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin1234` |
| Demo users | `user1` … `userN` | `demo1234` |

> ⚠️ Never ship these credentials — rotate them and set `DEBUG = False` before going live.

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/amazing-feature`
3. Commit your changes: `git commit -m "feat: add amazing feature"`
4. Push and open a Pull Request

---

## 📄 License

Released under the **MIT License** — free to use, modify, and distribute.

<div align="center">

**Built with ❤️ and Django by mohammadreza fasli**

</div>
