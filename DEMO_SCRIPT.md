# Presenter script: Docker demo from start to finish

## Opening (30 seconds)

"Today I will demonstrate how to containerize a small Python FastAPI backend using Docker. The API supports basic task CRUD operations. I will build a Docker image, run it as a container, test the endpoints, inspect the container, and clean up."

## Step 1 — Show the project structure

```text
docker_fastapi_demo/
├── app/
│   ├── __init__.py
│   └── main.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements.txt
├── README.md
└── DEMO_SCRIPT.md
```

Say:
- `main.py` contains the FastAPI endpoints and Pydantic request/response models.
- `requirements.txt` lists the Python packages.
- `Dockerfile` defines how to package the app.
- `.dockerignore` prevents unnecessary local files from being sent in the build context.

## Step 2 — Explain the Dockerfile

Read it top to bottom:

1. `FROM python:3.12-slim` — choose the base image with Python installed.
2. `WORKDIR /app` — set the working directory inside the image.
3. `COPY requirements.txt .` — copy dependency definitions first.
4. `RUN pip install ...` — install dependencies while building the image.
5. `COPY ./app ./app` — copy application code.
6. `EXPOSE 8000` — document the application port.
7. `CMD [...]` — start Uvicorn and listen on `0.0.0.0`, so traffic can reach it through the container network.

Why copy requirements before source code?
"Docker can reuse the dependency-installation layer when only application code changes, making later builds faster."

## Step 3 — Check Docker

Run:

```powershell
docker --version
docker info
```

Say:
"Docker Desktop provides the Docker engine that builds images and runs containers."

## Step 4 — Build the image

Run:

```powershell
docker build -t fastapi-docker-demo:1.0 .
```

Say:
"Docker reads the Dockerfile, sends the current directory as the build context, executes each instruction, and creates an image tagged `fastapi-docker-demo:1.0`."

Then:

```powershell
docker images
```

Say:
"This confirms that the image exists locally. An image is the packaged template; it is not the running application."

## Step 5 — Start the container

Run:

```powershell
docker run -d --name task-api-container -p 8000:8000 fastapi-docker-demo:1.0
```

Say:
"This creates a container from the image and runs it in the background. Port mapping forwards requests from my laptop's port 8000 to port 8000 inside the container."

Then:

```powershell
docker ps
docker logs task-api-container
```

Say:
"`docker ps` lists running containers. `docker logs` shows the application output."

## Step 6 — Test the backend

Open:

- http://localhost:8000/
- http://localhost:8000/health
- http://localhost:8000/docs

In Swagger:
- GET `/tasks`
- POST `/tasks` with `{"title":"Docker demo task","completed":false}`
- GET `/tasks` again
- PUT and DELETE the created task

Say:
"The API is running inside the container, but I can call it from my laptop because I published the container port."

## Step 7 — Look inside the container

Run:

```powershell
docker exec -it task-api-container sh
```

Inside:

```sh
pwd
ls
exit
```

Say:
"`docker exec` runs a command inside an already-running container. I am opening a shell to inspect the app files."

## Step 8 — Explain image versus container

Say:
"The image is the packaged template. The container is an instance created from that image. I can create multiple containers from one image, each with its own runtime state and port mapping."

Optional command:

```powershell
docker stats --no-stream task-api-container
```

## Step 9 — Stop and remove

Run:

```powershell
docker stop task-api-container
docker rm task-api-container
```

Say:
"Stopping a container stops its process. Removing it deletes that container instance. The image remains available until I remove it separately."

Optional:

```powershell
docker rmi fastapi-docker-demo:1.0
```

## Closing

"I have taken a Python backend, defined its runtime and dependencies in a Dockerfile, built a versioned image, started a container with port mapping, tested the API, inspected its logs and filesystem, and cleaned up. This makes the application easier to run consistently across development, testing, and deployment environments."

## Quick command cheat sheet

```powershell
docker --version
docker info
docker build -t fastapi-docker-demo:1.0 .
docker images
docker run -d --name task-api-container -p 8000:8000 fastapi-docker-demo:1.0
docker ps
docker logs task-api-container
docker exec -it task-api-container sh
docker stats --no-stream task-api-container
docker stop task-api-container
docker rm task-api-container
docker rmi fastapi-docker-demo:1.0
```

## Questions you may be asked

**Q: What is Docker?**  
Docker is a platform for packaging and running applications in isolated containers.

**Q: What is an image?**  
A read-only packaged template containing the application, runtime, and dependencies.

**Q: What is a container?**  
A running or stopped instance created from an image.

**Q: Why use `0.0.0.0` instead of `127.0.0.1` in the container?**  
`0.0.0.0` makes Uvicorn listen on all container network interfaces. Binding only to loopback can prevent access through Docker port publishing.

**Q: Does `EXPOSE 8000` publish the port?**  
No. `EXPOSE` documents the port. `-p 8000:8000` publishes/maps it.

**Q: What does `-d` mean?**  
Run the container in detached/background mode.

**Q: What happens if I edit `main.py`?**  
The running container does not automatically receive the changed file. Rebuild the image and recreate the container, unless a development bind mount is configured.

**Q: Is this production-ready?**  
It is a learning/demo project. Production systems also need persistent storage, configuration/secrets management, authentication, tests, monitoring, non-root execution, and deployment controls.

**Q: Where is the data stored?**  
In this demo, tasks are stored in application memory. Recreating the container resets them. A production app should use a database and persistent storage.
