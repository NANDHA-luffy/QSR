# QSR Inventory Management System

## Project Overview

The QSR Inventory Management System is a Python-based project developed to handle inventory operations in Quick Service Restaurants.

The project includes the following features:

- Adding and managing incoming stock.
- Validating batch IDs and expiry dates.
- Checking and removing expired stock.
- Allocating stock using the FEFO method.
- Comparing system stock with physical stock.
- Identifying inventory mismatches.
- Generating mismatch reports.
- Maintaining log files.

## Docker Setup

### 1. Building the Docker Image

First, navigate to the project folder:

```powershell
cd QSR_inventory
```

Build the Docker image using:

```powershell
docker build -t qsr_inventory .
```

To check whether the image was created:

```powershell
docker images
```

### 2. Running the Docker Container

Run the application inside a container:

```powershell
docker run -it --name qsr-inventory-container qsr_inventory
```

The application starts inside the container and allows the user to enter inventory details through the terminal.

### 3. Docker Volume Configuration

Create a named volume:

```powershell
docker volume create qsr_vol
```

Run the container with the volume attached:

```powershell
docker run -it --name qsr-volume-container --mount source=qsr_vol,target=/app/data qsr_inventory
```

The volume is used to store inventory data separately from the container. This helps retain the data even when the container is deleted.

To check the files stored in the volume:

```powershell
docker run --rm --mount source=qsr_vol,target=/app/data --entrypoint python qsr_inventory -c "import os; print(os.listdir('/app/data'))"
```

### 4. Environment Variables

Environment variables can be passed while running a container.

Development environment:

```powershell
docker run -it --name qsr-dev-container -e APP_ENV=development --mount source=qsr_vol,target=/app/data qsr_inventory
```

Production environment:

```powershell
docker run -it --name qsr-prod-container -e APP_ENV=production --mount source=qsr_vol,target=/app/data qsr_inventory
```

To check the environment variables:

```powershell
docker inspect qsr-dev-container --format "{{.Config.Env}}"
```

```powershell
docker inspect qsr-prod-container --format "{{.Config.Env}}"
```

Here, `-e` is used to pass an environment variable to the container. The `APP_ENV` value is stored in the container configuration. The Python application would need to read this variable to use it internally.

## Testing and Verification

The following commands were used to check the Docker setup:

**Check all containers:**

```powershell
docker ps -a
```

**Inspect container details:**

```powershell
docker inspect qsr-volume-container
```

**List Docker volumes:**

```powershell
docker volume ls
```

**Check volume contents:**

```powershell
docker run --rm --mount source=qsr_vol,target=/app/data --entrypoint python qsr_inventory -c "import os; print(os.listdir('/app/data'))"
```

These checks helped verify the container configuration, volume mounting, and data persistence.

## Prerequisites

- Python 3.15.3
- Docker Desktop
- Git
- Visual Studio Code

## Technologies Used

- Python
- Docker
- JSON
- Git and GitHub

## Docker Implementation – Key Learnings

During this implementation, I learned how to:

- Create a Docker image using a Dockerfile.
- Build and run containers.
- Work with Docker volumes to retain application data.
- Pass environment variables to containers.
- Inspect containers and check their configurations.
- Verify that application data remains available after container deletion.