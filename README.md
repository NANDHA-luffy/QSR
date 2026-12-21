# QSR Inventory Management System

## Project Overview

The QSR Inventory Management System is a Python-based project developed to handle inventory operations in Quick Service Restaurants.

### Features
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

Navigate to the project folder:

```powershell
cd QSR_inventory
```

Build the Docker image:

```powershell
docker build -t qsr_inventory .
```

Verify the image:

```powershell
docker images
```

### 2. Running the Docker Container

Run the application using:

```powershell
docker run -it --name qsr-inventory-container -e PYTHONUNBUFFERED=1 -v "${PWD}/data:/app/data" -v "${PWD}/logs:/app/logs" -v "${PWD}/reports:/app/reports" qsr_inventory:latest
```

The application runs interactively and accepts inventory details through the terminal.

### 3. Docker Volume Configuration (Bind Mounts)

Bind mounts connect local project folders with directories inside the Docker container.

- Local `data` folder → `/app/data`
- Local `logs` folder → `/app/logs`
- Local `reports` folder → `/app/reports`

This allows inventory data, log files, and generated reports to remain available in the local project folders even after the container stops or is removed.

To inspect the mounted folders:

```powershell
docker inspect qsr-inventory-container-v2 --format '{{json .Mounts}}'
```

### 4. Environment Variables

The `PYTHONUNBUFFERED` environment variable is configured to display Python output immediately without buffering.

Run the container with the environment variable:

```powershell
docker run -it -e PYTHONUNBUFFERED=1 qsr_inventory:latest
```

To verify the environment variable:

```powershell
docker inspect qsr-inventory-container-v2 --format '{{json .Config.Env}}'
```

The `-e` option passes environment variables to the container.

## Testing and Verification

The following Docker commands were used during testing:

**Check all containers:**

```powershell
docker ps -a
```

**Inspect container details:**

```powershell
docker inspect qsr-inventory-container-v2
```

**List Docker images:**

```powershell
docker images
```

**Inspect mounted folders:**

```powershell
docker inspect qsr-inventory-container-v2 --format '{{json .Mounts}}'
```

**Verify environment variables:**

```powershell
docker inspect qsr-inventory-container-v2 --format '{{json .Config.Env}}'
```

The application was tested successfully inside the Docker container using interactive terminal input.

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
- Build and run Docker containers.
- Configure bind mounts for persistent data storage.
- Pass environment variables to containers.
- Inspect container configurations.
- Test an interactive Python application inside Docker.
- Maintain project files outside the container using bind mounts.