# DMS Backend

Django-based Document Management System (DMS) backend API built with Django REST Framework, JWT authentication, PostgreSQL, and Docker.

---

## Tech Stack

* Python 3.12+
* Django & Django REST Framework
* PostgreSQL
* JWT Authentication
* Docker & Docker Compose

---

## Prerequisites

* Python 3.12+
* PostgreSQL 12+
* Docker & Docker Compose
* pip
* virtualenv (recommended)

---

## Environment Variables

Create a `.env` file in the project root.

```env
DEBUG=True
DJANGO_SECRET_KEY=your-secret-key

DATABASE_NAME=postgres
DATABASE_USER=postgres
DATABASE_PASSWORD=postgres
DATABASE_HOST=postgres
DATABASE_PORT=5432

PGADMIN_DEFAULT_EMAIL=admin@example.com
PGADMIN_DEFAULT_PASSWORD=admin@123
PGADMIN_DEFAULT_PORT=5051
```

> ⚠️ Never commit `.env` files to Git. Use `.env.example` instead.

---

## Local Setup (Without Docker)

### 1. Clone Repository

```bash
git clone <repository-url>
cd dms-backend/dms_backend
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

---

## Docker Setup (Local)

### 1. Build and Run Containers
<!-- first create docker-compose.local.yml then run below command  -->

```bash
docker compose -f docker-compose.local.yml up -d --build
```

### 2. View Logs

```bash
docker logs -f <container_id>
```

### 4. Stop Containers

```bash
docker compose -f docker-compose.local.yml down
```

---

## Authentication (JWT)

* JWT is used for authentication
* Login endpoint issues access & refresh tokens
* Pass token in headers:

```http
Authorization: Bearer <access_token>
```

---

## EC2 Deployment

### 1. Connect to EC2

```bash
ssh ubuntu@<EC2_IP>
```

### 2. Switch to Application User

```bash
sudo su - dms_user
```

### 3. Navigate to Project Directory

```bash
cd /srv/docuswift-dms-backend-onprim/
```

### 4. Pull Latest Code & Deploy

```bash
git pull origin staging
sudo docker compose up -d --build
```

### 5. View Container Logs

```bash
sudo docker logs -f <container_id>
```

---

## Production Checklist

* [ ] `DEBUG=False`
* [ ] Strong `DJANGO_SECRET_KEY`
* [ ] Proper `ALLOWED_HOSTS`
* [ ] HTTPS / SSL enabled
* [ ] Firewall & security groups configured
* [ ] Database backups enabled
* [ ] Log rotation configured
* [ ] Monitoring & alerts setup
* [ ] Environment-specific `.env` files
* [ ] Restrict CORS to trusted origins

---

## License

MIT
