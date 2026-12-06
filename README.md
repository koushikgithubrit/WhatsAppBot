# WhatsApp AI Reply Assistant

An intelligent WhatsApp message assistant that suggests contextual replies using Google Gemini API. Supports multilingual input (Hindi, English, etc.) and generates professional English reply suggestions.

## Features

- 🤖 **AI-Powered Reply Suggestions**: Uses Gemini API to understand context and suggest appropriate replies
- 🌐 **Multilingual Support**: Type in Hindi or any language, get English reply suggestions
- 📱 **WhatsApp Integration**: Monitors incoming messages and provides reply suggestions
- ⌨️ **Smart Keyboard Interface**: Easy-to-use interface for selecting and sending replies
- 🚀 **DevOps Ready**: Containerized with Docker, CI/CD pipeline included

## Architecture

```
┌─────────────────┐
│  WhatsApp Web   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Message Monitor│
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────┐
│  AI Service     │◄─────│ Gemini API   │
│  (Gemini)       │      └──────────────┘
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Reply Generator │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  UI/Keyboard    │
└─────────────────┘
```

## Technology Stack

- **Backend**: Python 3.11+
- **WhatsApp Integration**: `whatsapp-web.py` / `whatsapp-web.js`
- **AI/ML**: Google Gemini API
- **Containerization**: Docker & Docker Compose
- **CI/CD**: GitHub Actions
- **Frontend**: Flask (Web UI) or Browser Extension

## Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- Google Gemini API Key
- WhatsApp Web access

### Installation

1. Clone the repository
2. Copy `.env.example` to `.env` and add your Gemini API key
3. Run with Docker:
   ```bash
   docker-compose up -d
   ```
4. Or run locally:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

## Running the Project

### Requirements

- Python 3.11 or newer
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
- Chrome or Chromium if you want to use WhatsApp Web integration

### Run locally

1. Open a terminal in the project directory.
2. Create and activate a virtual environment:

   **Windows (PowerShell):**
   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the Python dependencies:
   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```
4. Create the environment file and local directories with `python setup.py`. Edit `.env` and set your Gemini key:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   ```
5. Start the application:
   ```bash
   python app.py
   ```
6. Open [http://localhost:5000](http://localhost:5000) in your browser. The health endpoint is available at [http://localhost:5000/api/health](http://localhost:5000/api/health).

Reply suggestion and translation features need a valid Gemini key. WhatsApp monitoring starts in the background; when WhatsApp Web opens, scan its QR code with your phone. The web UI's AI features can still be used if WhatsApp setup is unavailable.

### Run with Docker Compose

With Docker and the Compose plugin installed, create a `.env` file in the project root containing at least:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Then build and start the service:

```bash
docker compose up --build
```

Open [http://localhost:5000](http://localhost:5000). Stop the service with `Ctrl+C`, or run `docker compose down` in another terminal. The Compose file mounts `sessions/` and `logs/` in the project directory.

## Configuration

See `config/` directory for configuration files.

## DevOps

- Docker containers for easy deployment
- GitHub Actions for CI/CD
- Environment-based configuration
- Health checks and monitoring

## License

MIT

