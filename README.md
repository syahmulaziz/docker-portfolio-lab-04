# Docker Portfolio Lab 04 — Containerized FastAPI REST API

A containerized Employee Management REST API built with **Python, FastAPI, and Docker**.

This project demonstrates Docker image creation, container lifecycle management, runtime configuration, non-root execution, health checks, and image optimization practices.

## Technologies

- Python 3.15
- FastAPI
- Uvicorn
- Docker and Docker Desktop
- REST API / Swagger UI

## Architecture

```text
Client / Browser
       |
       | HTTP :8088
       v
Docker Host
       |
       | Port mapping 8088:8000
       v
Docker Container (employee-api:v3)
       |
       +-- FastAPI / Uvicorn :8000
       +-- /health
       +-- /employees
       +-- Non-root appuser
       +-- Docker HEALTHCHECK
```

## Features

- Retrieve all employees.
- Retrieve an employee by ID.
- Create an employee using HTTP POST.
- Return HTTP 404 for nonexistent employees.
- Configure application name, environment, and debug mode through environment variables.
- Run the application as a non-root Linux user.
- Monitor container health using Docker's HEALTHCHECK.

**Note:** Employee records are stored in application memory and reset when the container restarts. Persistent database storage is outside the scope of this lab.

## API Endpoints

| Method | Endpoint                   | Description             |
| ------ | -------------------------- | ----------------------- |
| GET    | `/`                        | Application information |
| GET    | `/health`                  | Health check            |
| GET    | `/employees`               | List employees          |
| GET    | `/employees/{employee_id}` | Retrieve employee by ID |
| POST   | `/employees`               | Create an employee      |

### Example POST request

```json
{
  "name": "Diana",
  "department": "Cloud Engineering"
}
```

## Getting Started

### Prerequisites

- Docker Desktop or a compatible Docker Engine
- Git

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/docker-portfolio-lab-04.git
cd docker-portfolio-lab-04
```

Replace `YOUR_USERNAME` with your GitHub username.

### Build the Docker image

```bash
docker build -t employee-api:v3 .
```

### Run the container

```bash
docker run -d \
  --name employee-api \
  -p 8088:8000 \
  -e APP_NAME="Employee API" \
  -e APP_ENV=development \
  -e DEBUG_MODE=false \
  employee-api:v3
```

For Windows PowerShell, place the command on one line or replace the Bash line-continuation characters (`\`) with PowerShell backticks.

### Test the application

- Home: http://localhost:8088/
- Health: http://localhost:8088/health
- Employees: http://localhost:8088/employees
- Swagger UI: http://localhost:8088/docs

### Inspect the container

```bash
docker ps
docker logs employee-api
docker exec employee-api whoami
docker inspect employee-api --format '{{.State.Health.Status}}'
```

Expected user: `appuser`.

Expected health status after startup: `healthy`.

### Stop and remove

```bash
docker stop employee-api
docker rm employee-api
```

## Docker Image Versioning

| Version | Improvements                                                |
| ------- | ----------------------------------------------------------- |
| `v1`    | Initial FastAPI application packaged with Docker            |
| `v2`    | Runtime configuration using environment variables           |
| `v3`    | Non-root user, pinned dependencies, and Docker health check |

Image tags demonstrate the progression of the lab. Only the latest Dockerfile is required to reproduce v3.

## Security and Best Practices

- Runs the application under a non-root Linux account.
- Uses a slim Python base image.
- Pins direct Python dependency versions.
- Uses `.dockerignore` to reduce unnecessary build context.
- Provides a Docker health check.
- Separates application configuration from the Docker image.
- Does not include passwords or credentials in source code.

For production use, additional measures would include full dependency locking, vulnerability scanning, resource limits, HTTPS, and persistent storage.

## Screenshots

1. Docker images v1, v2, and v3.
   ![Docker container health](screenshots/docker-images.png)

2. Container status showing `healthy` & non-root execution (`whoami`).
   ![Docker container health](screenshots/docker-verifications.png)

3. FastAPI Swagger UI & successful employee API response.
   ![Docker container health](screenshots/initial-employee.png)
   ![Docker container health](screenshots/add-new-employee.png)
   ![Docker container health](screenshots/new-employees-added.png)

## Lessons Learned

This project helped reinforce the difference between Docker images and containers, the importance of Dockerfile layer caching, the use of runtime environment variables, and the benefits of non-root execution and container health checks.

It also demonstrated that containerizing an application makes its runtime environment portable without requiring Python dependencies to be installed directly on the host.

## Future Improvements

- Add automated API tests.
- Integrate MySQL or PostgreSQL for persistent employee records.
- Add Docker Compose for multi-container deployment.
- Build and test Docker images using GitHub Actions.
- Publish versioned images to a container registry.
