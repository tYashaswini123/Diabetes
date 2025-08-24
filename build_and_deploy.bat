@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo 🏥 Diabetes Prediction App - Docker Build and Deploy
echo ==================================================

REM Configuration
set IMAGE_NAME=diabetes-prediction-app
set TAG=latest
set DOCKER_USERNAME=

REM Check if Docker is running
echo [INFO] Checking Docker status...
docker info >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Docker is not running. Please start Docker and try again.
    pause
    exit /b 1
)
echo [SUCCESS] Docker is running

REM Build Docker image
echo [INFO] Building Docker image...
docker build -t %IMAGE_NAME%:%TAG% .

if errorlevel 1 (
    echo [ERROR] Failed to build Docker image
    pause
    exit /b 1
)
echo [SUCCESS] Docker image built successfully: %IMAGE_NAME%:%TAG%

REM Test the container locally
echo [INFO] Testing container locally...
docker stop %IMAGE_NAME% 2>nul
docker rm %IMAGE_NAME% 2>nul

docker run -d --name %IMAGE_NAME% -p 8501:8501 %IMAGE_NAME%:%TAG%

echo [INFO] Waiting for container to start...
timeout /t 10 /nobreak >nul

REM Check if container is running
docker ps | findstr %IMAGE_NAME% >nul
if errorlevel 1 (
    echo [ERROR] Container failed to start
    docker logs %IMAGE_NAME%
    pause
    exit /b 1
)
echo [SUCCESS] Container is running successfully
echo [INFO] App is accessible at: http://localhost:8501

echo.
echo [INFO] Choose deployment option:
echo 1. Deploy with docker-compose (recommended)
echo 2. Push to Docker Hub
echo 3. Both
echo 4. Exit

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" goto deploy_compose
if "%choice%"=="2" goto push_dockerhub
if "%choice%"=="3" goto both
if "%choice%"=="4" goto exit
echo [ERROR] Invalid choice. Exiting...
pause
exit /b 1

:deploy_compose
echo [INFO] Deploying with docker-compose...
docker-compose down 2>nul
docker-compose up -d

if errorlevel 1 (
    echo [ERROR] Failed to deploy with docker-compose
    pause
    exit /b 1
)
echo [SUCCESS] Application deployed successfully with docker-compose
echo [INFO] App is accessible at: http://localhost:8501
echo [INFO] To view logs: docker-compose logs -f
echo [INFO] To stop: docker-compose down
goto end

:push_dockerhub
if "%DOCKER_USERNAME%"=="" (
    echo [WARNING] Docker Hub username not set. Skipping push to Docker Hub.
    echo [INFO] To push to Docker Hub, edit this script and set DOCKER_USERNAME
    goto end
)

echo [INFO] Pushing to Docker Hub...
docker tag %IMAGE_NAME%:%TAG% %DOCKER_USERNAME%/%IMAGE_NAME%:%TAG%
docker push %DOCKER_USERNAME%/%IMAGE_NAME%:%TAG%

if errorlevel 1 (
    echo [ERROR] Failed to push to Docker Hub
    pause
    exit /b 1
)
echo [SUCCESS] Image pushed to Docker Hub: %DOCKER_USERNAME%/%IMAGE_NAME%:%TAG%
echo [INFO] Pull command: docker pull %DOCKER_USERNAME%/%IMAGE_NAME%:%TAG%
goto end

:both
call :deploy_compose
call :push_dockerhub
goto end

:end
echo.
echo [SUCCESS] Build and deployment completed successfully!
echo.
echo [INFO] Quick commands:
echo   View logs: docker-compose logs -f
echo   Stop app: docker-compose down
echo   Restart: docker-compose restart
echo   Update: docker-compose pull ^&^& docker-compose up -d
pause

:exit
exit /b 0
