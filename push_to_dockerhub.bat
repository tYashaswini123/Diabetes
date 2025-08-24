@echo off
chcp 65001 >nul
echo 🐙 Pushing Diabetes Prediction App to Docker Hub
echo ================================================

echo.
echo [INFO] Current Docker images:
docker images | findstr diabetes-prediction-app

echo.
echo [INFO] To push to Docker Hub, you need to:
echo 1. Login to Docker Hub: docker login
echo 2. Tag your image with your username
echo 3. Push the image
echo.

set /p DOCKER_USERNAME="Enter your Docker Hub username: "
if "%DOCKER_USERNAME%"=="" (
    echo [ERROR] Username cannot be empty!
    pause
    exit /b 1
)

echo.
echo [INFO] Tagging image for Docker Hub...
docker tag diabetes-prediction-app:latest %DOCKER_USERNAME%/diabetes-prediction-app:latest

if errorlevel 1 (
    echo [ERROR] Failed to tag image
    pause
    exit /b 1
)

echo [SUCCESS] Image tagged successfully!

echo.
echo [INFO] Pushing to Docker Hub...
docker push %DOCKER_USERNAME%/diabetes-prediction-app:latest

if errorlevel 1 (
    echo [ERROR] Failed to push to Docker Hub
    echo [INFO] Make sure you're logged in: docker login
    pause
    exit /b 1
)

echo.
echo [SUCCESS] 🎉 Image pushed to Docker Hub successfully!
echo.
echo [INFO] Your image is now available at:
echo https://hub.docker.com/r/%DOCKER_USERNAME%/diabetes-prediction-app
echo.
echo [INFO] Others can pull it using:
echo docker pull %DOCKER_USERNAME%/diabetes-prediction-app:latest
echo.
pause
