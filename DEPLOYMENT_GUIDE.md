# VPS Deployment Guide for Grihokormi.com

Follow these steps to deploy the application on your Ubuntu VPS.

## 1. Initial Server Setup
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3-pip python3-venv nginx git -y
```

## 2. Clone and Setup Backend
```bash
git clone <your-repo-url> /var/www/grihokormi
cd /var/www/grihokormi/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set your production values
nano .env
python manage.py collectstatic
python manage.py migrate
```

## 3. Setup Gunicorn
```bash
sudo pip install gunicorn
# Run Gunicorn manually to test
gunicorn -c gunicorn.conf.py
```

## 4. Setup Frontend
```bash
# On your local machine, build the frontend
cd grihokormi-app
npm install
npm run build # Ensure .env.production is used
# Upload the 'dist' folder to /var/www/grihokormi/frontend/dist
```

## 5. Configure Nginx
```bash
sudo cp /var/www/grihokormi/backend/deployment/nginx.conf /etc/nginx/sites-available/grihokormi
sudo ln -s /etc/nginx/sites-available/grihokormi /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## 6. Setup SSL (Certbot)
```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d grihokormi.com -d www.grihokormi.com
```
