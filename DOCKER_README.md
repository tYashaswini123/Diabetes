# 🐳 Docker Deployment Guide

This guide will help you containerize and deploy your Diabetes Prediction Streamlit application using Docker.

## 📋 Prerequisites

- Docker Desktop installed and running
- Docker Compose (usually comes with Docker Desktop)
- Git (optional, for version control)

## 🚀 Quick Start

### Option 1: Using the Automated Script (Recommended)

#### For Windows:
```bash
# Double-click the file or run in Command Prompt
build_and_deploy.bat
```

#### For Linux/Mac:
```bash
# Make the script executable and run
chmod +x build_and_deploy.sh
./build_and_deploy.sh
```

### Option 2: Manual Docker Commands

#### 1. Build the Docker Image
```bash
docker build -t diabetes-prediction-app:latest .
```

#### 2. Run the Container
```bash
docker run -d --name diabetes-app -p 8501:8501 diabetes-prediction-app:latest
```

#### 3. Access the Application
Open your browser and go to: `http://localhost:8501`

## 🐙 Push to Docker Hub

### 1. Login to Docker Hub
```bash
docker login
```

### 2. Tag Your Image
```bash
docker tag diabetes-prediction-app:latest YOUR_USERNAME/diabetes-prediction-app:latest
```

### 3. Push to Docker Hub
```bash
docker push YOUR_USERNAME/diabetes-prediction-app:latest
```

### 4. Pull from Anywhere
```bash
docker pull YOUR_USERNAME/diabetes-prediction-app:latest
```

## 🐳 Docker Compose Deployment

### 1. Deploy with Docker Compose
```bash
docker-compose up -d
```

### 2. View Logs
```bash
docker-compose logs -f
```

### 3. Stop the Application
```bash
docker-compose down
```

### 4. Restart
```bash
docker-compose restart
```

## 📁 Project Structure

```
Diabetes/
├── streamlit_app.py          # Main Streamlit application
├── Dockerfile                # Docker image configuration
├── docker-compose.yml        # Docker Compose configuration
├── requirements.txt          # Python dependencies
├── .dockerignore            # Files to exclude from Docker build
├── build_and_deploy.sh      # Linux/Mac deployment script
├── build_and_deploy.bat     # Windows deployment script
├── diabetes.csv             # Dataset
├── clf_outcome.pkl          # Trained model
├── scaler.pkl               # Feature scaler
└── README.md                # Project documentation
```

## 🔧 Configuration

### Environment Variables

The following environment variables can be customized:

- `STREAMLIT_SERVER_PORT`: Port for the Streamlit server (default: 8501)
- `STREAMLIT_SERVER_ADDRESS`: Server address (default: 0.0.0.0)
- `PYTHONUNBUFFERED`: Python output buffering (default: 1)

### Port Configuration

The application runs on port 8501 by default. You can change this in:

1. **Dockerfile**: Update the `EXPOSE` directive
2. **docker-compose.yml**: Update the ports mapping
3. **Build scripts**: Update the port references

## 🚀 Production Deployment

### 1. Multi-Stage Build (Optional)
For production, you can create a multi-stage Dockerfile to reduce image size:

```dockerfile
# Build stage
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Production stage
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
ENV PATH=/root/.local/bin:$PATH
EXPOSE 8501
CMD ["streamlit", "run", "streamlit_app.py"]
```

### 2. Environment-Specific Configurations
Create different docker-compose files for different environments:

- `docker-compose.yml` (development)
- `docker-compose.prod.yml` (production)
- `docker-compose.test.yml` (testing)

### 3. Health Checks
The application includes health checks to monitor container status:

```bash
# Check container health
docker ps
docker inspect diabetes-prediction-app
```

## 🔍 Troubleshooting

### Common Issues

#### 1. Port Already in Use
```bash
# Check what's using port 8501
netstat -ano | findstr :8501  # Windows
lsof -i :8501                 # Linux/Mac

# Stop the conflicting service or change the port
```

#### 2. Container Won't Start
```bash
# Check container logs
docker logs diabetes-prediction-app

# Check container status
docker ps -a
```

#### 3. Build Failures
```bash
# Clean Docker cache
docker system prune -a

# Rebuild without cache
docker build --no-cache -t diabetes-prediction-app:latest .
```

#### 4. Permission Issues (Linux/Mac)
```bash
# Fix script permissions
chmod +x build_and_deploy.sh

# Run with sudo if needed
sudo ./build_and_deploy.sh
```

### Debug Commands

```bash
# Inspect running containers
docker ps

# View container logs
docker logs diabetes-prediction-app

# Execute commands in container
docker exec -it diabetes-prediction-app /bin/bash

# Check container resources
docker stats diabetes-prediction-app

# View image details
docker inspect diabetes-prediction-app:latest
```

## 📊 Monitoring and Logs

### View Application Logs
```bash
# Streamlit logs
docker-compose logs -f diabetes-prediction-app

# Container logs
docker logs -f diabetes-prediction-app
```

### Monitor Performance
```bash
# Container statistics
docker stats diabetes-prediction-app

# Resource usage
docker system df
```

## 🔄 Updates and Maintenance

### Update the Application
```bash
# Pull latest changes
git pull origin main

# Rebuild and redeploy
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Update Dependencies
```bash
# Update requirements.txt
# Rebuild the image
docker-compose build --no-cache
docker-compose up -d
```

### Clean Up
```bash
# Remove unused containers, images, and volumes
docker system prune -a

# Remove specific resources
docker rmi diabetes-prediction-app:latest
docker volume prune
```

## 🌐 Network Configuration

### Custom Network
```bash
# Create custom network
docker network create diabetes-network

# Run container with custom network
docker run -d --name diabetes-app --network diabetes-network -p 8501:8501 diabetes-prediction-app:latest
```

### Reverse Proxy (Optional)
For production, you might want to use a reverse proxy like Nginx:

```yaml
# docker-compose.prod.yml
version: '3.8'
services:
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - diabetes-prediction-app
  
  diabetes-prediction-app:
    build: .
    expose:
      - "8501"
    networks:
      - diabetes-network

networks:
  diabetes-network:
    driver: bridge
```

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Streamlit Deployment](https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app)
- [Docker Hub](https://hub.docker.com/)

## 🤝 Support

If you encounter any issues:

1. Check the troubleshooting section above
2. Review container logs: `docker logs diabetes-prediction-app`
3. Ensure Docker is running and has sufficient resources
4. Verify all required files are present in the project directory

## 📄 License

This project is for educational and research purposes. Feel free to modify and distribute as needed.
