# Running PyPriceWatcher from Docker

This guide details the complete process for running PyPriceWatcher using the official Docker image.

## 1. Prerequisites

- **Docker Desktop** (or Docker Engine) must be installed and running.
  - [Download Docker Desktop](https://www.docker.com/products/docker-desktop/)

## 2. Pull the Image

Open your terminal (PowerShell, Command Prompt, or Bash) and run:

```bash
docker pull joelowrance/pypricewatcher:latest
```

This downloads the latest version of the application to your machine.

## 3. Configuration

The application uses environment variables for configuration. You can pass these to Docker using the `-e` flag.

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///pricewatcher.db` | Connection string. For persistence, use `sqlite:////data/pricewatcher.db`. |
| `CHECK_INTERVAL_MINUTES` | `120` | How often (in minutes) to check prices. |
| `DISCORD_WEBHOOK_URL` | *None* | (Optional) URL for Discord notifications. |

## 4. Running the Application

### Option A: Quick Start (No Data Saving)
Use this for testing. **Warning:** All data (products, price history) will be deleted when you stop the container.

```bash
docker run -p 8000:8000 -d joelowrance/pypricewatcher:latest
```

### Option B: Persistent Data (Recommended)
This method saves your data to a folder on your computer so it survives restarts.

**1. Create a data folder** (e.g., `C:\pypricewatcher_data` or `~/pypricewatcher_data`).

**2. Run the command:**

*Windows (PowerShell):*
```powershell
# Adjust "C:\pypricewatcher_data" to your actual folder path
docker run -d `
  -p 8000:8000 `
  -v "C:\pypricewatcher_data:/data" `
  -e DATABASE_URL=sqlite:////data/pricewatcher.db `
  --name pypricewatcher `
  joelowrance/pypricewatcher:latest
```

*Mac/Linux:*
```bash
# Adjust "~/pypricewatcher_data" to your actual folder path
docker run -d \
  -p 8000:8000 \
  -v ~/pypricewatcher_data:/data \
  -e DATABASE_URL=sqlite:////data/pricewatcher.db \
  --name pypricewatcher \
  joelowrance/pypricewatcher:latest
```

## 5. Accessing the App

Open your web browser and go to:
[http://localhost:8000](http://localhost:8000)

## 6. Managing the Container

**To stop the app:**
```bash
docker stop pypricewatcher
```

**To start it again:**
```bash
docker start pypricewatcher
```

**To remove the container (to run a fresh one):**
```bash
docker rm pypricewatcher
```
