# MCP Client - Browser Automation

This project uses Playwright for browser automation to search Google for the latest AI news.

## Setup

1. Install dependencies:
   ```bash
   cd mcp_client
   uv sync
   ```

2. Install Playwright browsers:
   ```bash
   uv run playwright install
   ```

## Usage

Run the browser automation script:
```bash
uv run python browser_automation.py
```

## Features

- ✅ Opens Google Chrome browser
- ✅ Searches for "latest AI news"
- ✅ Extracts top 5 search results
- ✅ Displays titles and URLs
- ✅ Browser stays open for 5 seconds to view results

## Requirements

- Python 3.12+
- Playwright
- MCP SDK

