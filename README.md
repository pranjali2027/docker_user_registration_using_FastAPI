# Docker User Registration Using FastAPI

A CRUD user-registration API using FastAPI, PostgreSQL, SQLAlchemy, Alembic, Docker Compose and GitHub Actions.

## Project structure
- `app/`: API, database, models and Pydantic schemas
- `alembic/`: database migration
- `tests/`: automated CRUD test
- `Dockerfile`: application image
- `docker-compose.yml`: PostgreSQL and API services
- `.github/workflows/main.yml`: Docker Hub build-and-push workflow

## Run locally with Docker Desktop
1. Copy `.env.example` to `.env` and set a private `POSTGRES_PASSWORD`.
2. In this folder run:
   ```powershell
   docker compose config
   docker compose build app
   docker compose up -d db
   docker compose run --rm app alembic upgrade head
   docker compose up -d
   docker compose ps
   ```
3. Open http://localhost:8000/docs

## Practical
Use Swagger UI:
- `POST /users/` — create five users with your own details / test data
- `GET /users/` — list users
- `GET /users/{user_id}` — fetch one user by ID
- `PUT /users/{user_id}` — update one user's details
- `DELETE /users/{user_id}` — delete one user

Take genuine screenshots of successful requests and responses for your practical PDF.

## Tests
```powershell
python -m pip install -r requirements.txt
python -m pytest -v
```

## GitHub Actions / Docker Hub
Create GitHub repository `Docker_User_Registration_Using_FastAPI`. Add repository Actions secrets:
- `DOCKER_USERNAME`: your Docker Hub username
- `DOCKER_PASSWORD`: your Docker Hub read/write access token

Commit and push the project to branch `main`. The workflow at `.github/workflows/main.yml` builds and pushes:
`YOUR_DOCKERHUB_USERNAME/user-management-api:latest`

Replace `YOUR_DOCKERHUB_USERNAME` with your actual Docker Hub username when sharing the image link. Never commit `.env` or access tokens.
