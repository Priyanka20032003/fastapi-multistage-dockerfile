# FastAPI Docker Demo

A beginner-friendly CRUD backend used to demonstrate how to package a Python API into a Docker image and run it as a container.

## Requirements

- Docker Desktop installed and running
- PowerShell (Windows) or a terminal
- A browser

No local Python installation is required to build or run the container.

## 1. Open the project

Extract the ZIP, open PowerShell in the `docker_fastapi_demo` folder, and run:

```powershell
docker --version
docker info
```

`docker info` should return server information. If it cannot connect, start Docker Desktop and retry.

## 2. Build the image

```powershell
docker build -t fastapi-docker-demo:1.0 .
```

Meaning:
- `docker build`: build an image from the Dockerfile
- `-t`: assign a name and tag
- `fastapi-docker-demo`: image name
- `1.0`: image tag/version
- `.`: use the current folder as the build context

## 3. Verify the image

```powershell
docker images
```

Find `fastapi-docker-demo` with tag `1.0`.

## 4. Run a container

```powershell
docker run -d --name task-api-container -p 8000:8000 fastapi-docker-demo:1.0
```

Meaning:
- `docker run`: create and start a container
- `-d`: detached/background mode
- `--name`: assign a readable container name
- `-p 8000:8000`: map host port 8000 to container port 8000
- final value: image to run

## 5. Verify the running container

```powershell
docker ps
docker logs task-api-container
```

Open these URLs:
- API: http://localhost:8000/
- Health: http://localhost:8000/health
- Swagger UI: http://localhost:8000/docs

## 6. Demonstrate API operations in Swagger

At `http://localhost:8000/docs`:

1. Expand `GET /tasks` and click **Try it out**, then **Execute**.
2. Expand `POST /tasks`, click **Try it out**, and use:

```json
{
  "title": "Demonstrate Docker",
  "completed": false
}
```

3. Execute `GET /tasks` again and show the new task.
4. Use `PUT /tasks/{task_id}` to change its title/completed value.
5. Use `DELETE /tasks/{task_id}` to delete it.
6. Request a non-existing ID to demonstrate the `404` response.

## 7. Demonstrate container management

```powershell
docker inspect task-api-container
docker exec -it task-api-container sh
```

Inside the container, run:

```sh
pwd
ls
exit
```

Then show resource usage:

```powershell
docker stats --no-stream task-api-container
```

## 8. Stop and remove resources

```powershell
docker stop task-api-container
docker ps -a
docker rm task-api-container
```

Remove the image only if you no longer need it:

```powershell
docker rmi fastapi-docker-demo:1.0
```

## Optional: rebuild after changing code

If you change the Python source code, rebuild the image and recreate the container:

```powershell
docker build -t fastapi-docker-demo:1.1 .
docker run -d --name task-api-container-v11 -p 8001:8000 fastapi-docker-demo:1.1
```

Then open http://localhost:8001/docs.

## Important demo concepts

- **Image:** a packaged, read-only template containing the app, Python runtime, and dependencies.
- **Container:** a running (or stopped) instance created from an image.
- **Dockerfile:** instructions Docker follows to build the image.
- **Build context (`.`):** files Docker is allowed to use during the build.
- **Port mapping:** connects a host port to a container port. Here, host `8000` forwards to container `8000`.
- **Layer:** each Dockerfile instruction such as `RUN` or `COPY` can create a reusable image layer.
- **EXPOSE:** documents the port the app listens on; it does not publish the port by itself.
- **CMD:** the default process started when a container launches.

## Troubleshooting

### Port 8000 is already in use

Use another host port:

```powershell
docker run -d --name task-api-container -p 8001:8000 fastapi-docker-demo:1.0
```

Open http://localhost:8001/docs.

### Container exits immediately

```powershell
docker ps -a
docker logs task-api-container
```

Read the error in the logs. Check that the image built successfully and that the container command is correct.

### Container name already exists

Remove the old container first:

```powershell
docker rm -f task-api-container
```

Then run the `docker run` command again.

### API data resets

This demo stores tasks in memory. Data is reset when the container is recreated. This is intentional for a first Docker demo; a real application should use persistent storage such as PostgreSQL.
