# PyPriceWatcher on Docker

This guide provides instructions for building and running PyPriceWatcher using Docker.

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) installed on your machine.

## Building the Image

Open your terminal, navigate to the project root directory, and run the following command to build the Docker image:

```bash
docker build -t pypricewatcher .
```

## Running the Container

### Quick Start (Ephemeral)
This command runs the application, but **all data (products, prices) will be lost** when the container is removed.

```bash
docker run -p 8000:8000 pypricewatcher
```

Access the application at `http://localhost:8000`.

### Running with Data Persistence
To ensure your tracked products and price history are saved, you should mount a volume for the database.

**Option A: Using a Docker Named Volume (Recommended)**
This creates a managed volume inside Docker to store your data.

```bash
docker run -d \
  -p 8000:8000 \
  -v pypricewatcher-data:/data \
  -e DATABASE_URL=sqlite:////data/pricewatcher.db \
  --name pypricewatcher \
  pypricewatcher
```

**Option B: Using a Local Directory (Bind Mount)**
This stores the database file in a folder on your host machine.

*Linux/macOS:*
```bash
docker run -d \
  -p 8000:8000 \
  -v $(pwd)/data:/data \
  -e DATABASE_URL=sqlite:////data/pricewatcher.db \
  --name pypricewatcher \
  pypricewatcher
```

*Windows (PowerShell):*
```powershell
docker run -d `
  -p 8000:8000 `
  -v ${PWD}/data:/data `
  -e DATABASE_URL=sqlite:////data/pricewatcher.db `
  --name pypricewatcher `
  pypricewatcher
```

## Configuration

You can configure the application behavior using environment variables passed with the `-e` flag.

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///pricewatcher.db` | The connection string for the database. Use `sqlite:////data/pricewatcher.db` if using the persistence method above. |
| `CHECK_INTERVAL_MINUTES` | `120` | The interval (in minutes) at which the background scheduler checks for price updates. |

### Example: Custom Check Interval
To set the price check interval to every 60 minutes:

```bash
docker run -d -p 8000:8000 -e CHECK_INTERVAL_MINUTES=60 pypricewatcher
```
