# Deployment Guide

## Local Development

### Prerequisites
- Python 3.11+
- Google Chrome browser
- Gemini API key

### Setup

1. **Clone and navigate to project**
   ```bash
   cd WhatsappBot
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your GEMINI_API_KEY
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Access the UI**
   - Open browser: http://localhost:5000
   - Scan QR code when WhatsApp Web loads
   - Start using the assistant!

## Docker Deployment

### Build and Run

1. **Build the image**
   ```bash
   docker build -t whatsapp-ai-assistant .
   ```

2. **Run with Docker Compose**
   ```bash
   docker-compose up -d
   ```

3. **View logs**
   ```bash
   docker-compose logs -f
   ```

4. **Stop the service**
   ```bash
   docker-compose down
   ```

### Environment Variables for Docker

Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_key_here
WHATSAPP_HEADLESS=true
FLASK_ENV=production
```

## Production Deployment

### Using Docker Compose

1. **Set production environment variables**
   ```bash
   export GEMINI_API_KEY=your_production_key
   export FLASK_ENV=production
   export WHATSAPP_HEADLESS=true
   ```

2. **Deploy**
   ```bash
   docker-compose -f docker-compose.yml up -d
   ```

### Using Kubernetes (Optional)

See `k8s/` directory for Kubernetes manifests (if created).

## Monitoring

- Health check: `GET http://localhost:5000/api/health`
- Logs: Check `logs/` directory or Docker logs

## Troubleshooting

### WhatsApp Connection Issues
- Ensure Chrome/ChromeDriver is properly installed
- Check if WhatsApp Web is accessible
- Verify session directory permissions

### API Issues
- Verify Gemini API key is correct
- Check API rate limits
- Review error logs

### Docker Issues
- Ensure Docker has enough memory (2GB+)
- Check `shm_size` in docker-compose.yml
- Verify port 5000 is not in use

