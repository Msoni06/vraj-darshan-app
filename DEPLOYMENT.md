# Vraj Darshan - Deployment Guide

## Development Deployment

### Quick Start (Windows)

```bash
# Run the setup script
setup.bat

# Start the application
run.bat
```

### Quick Start (macOS/Linux)

```bash
# Make scripts executable
chmod +x setup.sh run.sh

# Run the setup script
./setup.sh

# Start the application
./run.sh
```

### Manual Setup

1. **Create Virtual Environment**
   ```bash
   python -m venv venv
   ```

2. **Activate Virtual Environment**
   
   Windows:
   ```bash
   venv\Scripts\activate
   ```
   
   macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Application**
   ```bash
   python app.py
   ```

5. **Access Application**
   
   Open browser: `http://localhost:5000`

## Production Deployment

### Prerequisites

- Python 3.8+
- Web server (Nginx/Apache)
- WSGI server (Gunicorn/uWSGI)
- SSL certificate (recommended)

### Using Gunicorn (Linux)

1. **Install Gunicorn**
   ```bash
   pip install gunicorn
   ```

2. **Create WSGI Entry Point**
   
   Create `wsgi.py`:
   ```python
   from app import app
   
   if __name__ == "__main__":
       app.run()
   ```

3. **Run with Gunicorn**
   ```bash
   gunicorn --bind 0.0.0.0:8000 --workers 4 wsgi:app
   ```

4. **Create Systemd Service**
   
   Create `/etc/systemd/system/vraj-darshan.service`:
   ```ini
   [Unit]
   Description=Vraj Darshan Event Management
   After=network.target
   
   [Service]
   User=www-data
   Group=www-data
   WorkingDirectory=/path/to/vraj-darshan
   Environment="PATH=/path/to/vraj-darshan/venv/bin"
   Environment="SECRET_KEY=your-secure-secret-key"
   ExecStart=/path/to/vraj-darshan/venv/bin/gunicorn --bind 0.0.0.0:8000 --workers 4 wsgi:app
   
   [Install]
   WantedBy=multi-user.target
   ```

5. **Enable and Start Service**
   ```bash
   sudo systemctl enable vraj-darshan
   sudo systemctl start vraj-darshan
   ```

### Nginx Configuration

Create `/etc/nginx/sites-available/vraj-darshan`:

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    location /static {
        alias /path/to/vraj-darshan/static;
        expires 30d;
    }
}
```

Enable the site:
```bash
sudo ln -s /etc/nginx/sites-available/vraj-darshan /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### SSL with Let's Encrypt

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

## Environment Variables

Set these environment variables for production:

```bash
# Required
export SECRET_KEY="your-very-secure-random-secret-key-here"

# Optional
export FLASK_ENV="production"
export FLASK_DEBUG="0"
```

### Generating Secure Secret Key

```python
import secrets
print(secrets.token_hex(32))
```

## Security Checklist

- [ ] Set secure SECRET_KEY
- [ ] Disable debug mode in production
- [ ] Use HTTPS (SSL certificate)
- [ ] Set secure session cookies
- [ ] Implement rate limiting
- [ ] Regular backups of data directory
- [ ] Keep dependencies updated
- [ ] Use firewall rules
- [ ] Monitor application logs
- [ ] Implement proper file permissions

## File Permissions

```bash
# Application files
chmod 755 /path/to/vraj-darshan
chmod 644 /path/to/vraj-darshan/*.py

# Data directory (writable by application)
chmod 755 /path/to/vraj-darshan/data
chmod 644 /path/to/vraj-darshan/data/*.json

# Reminders directory
chmod 755 /path/to/vraj-darshan/data/reminders
chmod 644 /path/to/vraj-darshan/data/reminders/*.json
```

## Backup Strategy

### Automated Backup Script

Create `backup.sh`:

```bash
#!/bin/bash

BACKUP_DIR="/path/to/backups"
APP_DIR="/path/to/vraj-darshan"
DATE=$(date +%Y%m%d_%H%M%S)

# Create backup directory
mkdir -p "$BACKUP_DIR"

# Backup data directory
tar -czf "$BACKUP_DIR/vraj-darshan-data-$DATE.tar.gz" "$APP_DIR/data"

# Keep only last 30 days of backups
find "$BACKUP_DIR" -name "vraj-darshan-data-*.tar.gz" -mtime +30 -delete

echo "Backup completed: vraj-darshan-data-$DATE.tar.gz"
```

Add to crontab for daily backups:
```bash
0 2 * * * /path/to/backup.sh
```

## Monitoring

### Application Logs

```bash
# View application logs
sudo journalctl -u vraj-darshan -f

# View Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Health Check Endpoint

Add to `routes.py`:

```python
@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})
```

## Performance Optimization

### Production Settings

In `app.py`:

```python
# Disable debug mode
app.config['DEBUG'] = False

# Enable production optimizations
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 31536000  # 1 year cache for static files
```

### Gunicorn Workers

Calculate optimal workers:
```
workers = (2 x CPU cores) + 1
```

Example for 4 CPU cores:
```bash
gunicorn --workers 9 --bind 0.0.0.0:8000 wsgi:app
```

## Troubleshooting

### Application Won't Start

1. Check Python version: `python --version`
2. Verify dependencies: `pip list`
3. Check logs: `sudo journalctl -u vraj-darshan -n 50`
4. Verify file permissions
5. Check SECRET_KEY is set

### Database/Storage Issues

1. Verify data directory exists
2. Check file permissions
3. Ensure sufficient disk space
4. Review JSON file integrity

### Performance Issues

1. Increase Gunicorn workers
2. Enable Nginx caching
3. Optimize static file serving
4. Monitor system resources

## Scaling Considerations

### Horizontal Scaling

For multiple servers:

1. **Shared Storage**: Use NFS or cloud storage for data directory
2. **Load Balancer**: Distribute traffic across servers
3. **Session Management**: Use Redis for shared sessions
4. **Database Migration**: Consider moving from JSON to PostgreSQL/MySQL

### Vertical Scaling

- Increase server resources (CPU, RAM)
- Optimize Gunicorn worker count
- Enable caching mechanisms

## Docker Deployment (Optional)

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p data/reminders

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "wsgi:app"]
```

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    volumes:
      - ./data:/app/data
    environment:
      - SECRET_KEY=${SECRET_KEY}
    restart: unless-stopped
```

Run with Docker:
```bash
docker-compose up -d
```

## Maintenance

### Updating Application

```bash
# Backup data
./backup.sh

# Pull latest code
git pull

# Activate virtual environment
source venv/bin/activate

# Update dependencies
pip install -r requirements.txt --upgrade

# Restart service
sudo systemctl restart vraj-darshan
```

### Database Maintenance

```bash
# Backup data
cp -r data data_backup_$(date +%Y%m%d)

# Clean old reminders (older than 90 days)
find data/reminders -name "*.json" -mtime +90 -delete
```

## Support

For production deployment issues:

1. Check application logs
2. Review Nginx/Apache logs
3. Verify system resources
4. Check firewall rules
5. Review security settings

## License

This deployment guide is part of the Vraj Darshan project.
