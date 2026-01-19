# PyPriceWatcher on Docker

This guide provides instructions for building and running PyPriceWatcher using Docker.

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/) installed on your machine.

## Building the Image

Open your terminal, navigate to the project root directory, and run the following command to build the Docker image:

```bash
docker build -t pypricewatcher .
```

## Pulling from Docker Hub

Alternatively, you can pull the latest pre-built image from Docker Hub:

```bash
docker pull joelowrance/pypricewatcher:latest
```

## Running the Container

### Quick Start (Ephemeral)
This command runs the application using the pulled image, but **all data (products, prices) will be lost** when the container is removed.

```bash
docker run -p 8000:8000 -d joelowrance/pypricewatcher:latest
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
  joelowrance/pypricewatcher:latest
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
  joelowrance/pypricewatcher:latest
```

*Windows (PowerShell):*
```powershell
docker run -d `
  -p 8000:8000 `
  -v ${PWD}/data:/data `
  -e DATABASE_URL=sqlite:////data/pricewatcher.db `
  --name pypricewatcher `
  joelowrance/pypricewatcher:latest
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

## Using Docker Compose

To simplify running the application with persistence, a `docker-compose.yml` file is provided.

To run the application **building locally**:
```bash
docker-compose up -d
```

To run using the **Docker Hub image**, you would need to modify the `docker-compose.yml` to use `image: joelowrance/pypricewatcher:latest` instead of `build: .`, or just use the `docker run` commands above.

This will:
- Build the image if needed.
- Start the container on port 8000.
- Mount `d:\dockerdata\` to `/data` for persistence.
- Set the database URL to use the mounted volume.

To stop the application:
```bash
docker-compose down
```

## Discord Notifications

PyPriceWatcher can send notifications to a Discord channel when a price drop is detected.

### Setup

1.  **Create a Webhook**:
    *   Open your Discord Server Settings > Integrations > Webhooks.
    *   Create a New Webhook, name it "PriceWatcher", and copy the **Webhook URL**.

2.  **Configuration**:
    *   Create a `.env` file in the project root (use `.env.example` as a template).
    *   Add your Webhook URL:
        ```env
        DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/your-webhook-url...
        ```

3.  **Run**:
    *   Restart your application (`docker-compose down && docker-compose up -d`) to load the new configuration.

Notifications will now be sent automatically when a tracked product's price drops below your target price.

