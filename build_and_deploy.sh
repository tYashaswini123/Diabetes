#!/bin/bash

# Diabetes Prediction App Docker Build and Deploy Script
# Author: Yashaswini T

set -e

echo "🏥 Diabetes Prediction App - Docker Build and Deploy"
echo "=================================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
IMAGE_NAME="diabetes-prediction-app"
TAG="latest"
DOCKER_USERNAME=""  # Add your Docker Hub username here

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Docker is running
check_docker() {
    print_status "Checking Docker status..."
    if ! docker info > /dev/null 2>&1; then
        print_error "Docker is not running. Please start Docker and try again."
        exit 1
    fi
    print_success "Docker is running"
}

# Build Docker image
build_image() {
    print_status "Building Docker image..."
    
    # Remove existing image if it exists
    if docker images | grep -q "$IMAGE_NAME"; then
        print_status "Removing existing image..."
        docker rmi "$IMAGE_NAME:$TAG" || true
    fi
    
    # Build new image
    docker build -t "$IMAGE_NAME:$TAG" .
    
    if [ $? -eq 0 ]; then
        print_success "Docker image built successfully: $IMAGE_NAME:$TAG"
    else
        print_error "Failed to build Docker image"
        exit 1
    fi
}

# Test the container locally
test_container() {
    print_status "Testing container locally..."
    
    # Stop existing container if running
    docker stop "$IMAGE_NAME" 2>/dev/null || true
    docker rm "$IMAGE_NAME" 2>/dev/null || true
    
    # Run container in background
    docker run -d --name "$IMAGE_NAME" -p 8501:8501 "$IMAGE_NAME:$TAG"
    
    # Wait for container to start
    print_status "Waiting for container to start..."
    sleep 10
    
    # Check if container is running
    if docker ps | grep -q "$IMAGE_NAME"; then
        print_success "Container is running successfully"
        print_status "App is accessible at: http://localhost:8501"
    else
        print_error "Container failed to start"
        docker logs "$IMAGE_NAME"
        exit 1
    fi
}

# Tag and push to Docker Hub
push_to_dockerhub() {
    if [ -z "$DOCKER_USERNAME" ]; then
        print_warning "Docker Hub username not set. Skipping push to Docker Hub."
        print_status "To push to Docker Hub, edit this script and set DOCKER_USERNAME"
        return
    fi
    
    print_status "Pushing to Docker Hub..."
    
    # Tag for Docker Hub
    docker tag "$IMAGE_NAME:$TAG" "$DOCKER_USERNAME/$IMAGE_NAME:$TAG"
    
    # Push to Docker Hub
    docker push "$DOCKER_USERNAME/$IMAGE_NAME:$TAG"
    
    if [ $? -eq 0 ]; then
        print_success "Image pushed to Docker Hub: $DOCKER_USERNAME/$IMAGE_NAME:$TAG"
        print_status "Pull command: docker pull $DOCKER_USERNAME/$IMAGE_NAME:$TAG"
    else
        print_error "Failed to push to Docker Hub"
        exit 1
    fi
}

# Deploy using docker-compose
deploy_compose() {
    print_status "Deploying with docker-compose..."
    
    # Stop existing services
    docker-compose down 2>/dev/null || true
    
    # Start services
    docker-compose up -d
    
    if [ $? -eq 0 ]; then
        print_success "Application deployed successfully with docker-compose"
        print_status "App is accessible at: http://localhost:8501"
        print_status "To view logs: docker-compose logs -f"
        print_status "To stop: docker-compose down"
    else
        print_error "Failed to deploy with docker-compose"
        exit 1
    fi
}

# Main execution
main() {
    echo ""
    print_status "Starting build and deployment process..."
    
    check_docker
    build_image
    test_container
    
    echo ""
    print_status "Choose deployment option:"
    echo "1. Deploy with docker-compose (recommended)"
    echo "2. Push to Docker Hub"
    echo "3. Both"
    echo "4. Exit"
    
    read -p "Enter your choice (1-4): " choice
    
    case $choice in
        1)
            deploy_compose
            ;;
        2)
            push_to_dockerhub
            ;;
        3)
            deploy_compose
            push_to_dockerhub
            ;;
        4)
            print_status "Exiting..."
            exit 0
            ;;
        *)
            print_error "Invalid choice. Exiting..."
            exit 1
            ;;
    esac
    
    echo ""
    print_success "Build and deployment completed successfully!"
    echo ""
    print_status "Quick commands:"
    echo "  View logs: docker-compose logs -f"
    echo "  Stop app: docker-compose down"
    echo "  Restart: docker-compose restart"
    echo "  Update: docker-compose pull && docker-compose up -d"
}

# Run main function
main "$@"
