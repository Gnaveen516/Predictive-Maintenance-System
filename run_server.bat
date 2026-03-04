@echo off
echo ========================================
echo Predictive Maintenance System
echo ========================================
echo.
echo Starting FastAPI server...
echo.
echo Server will be available at:
echo http://localhost:8000
echo.
echo API Documentation:
echo http://localhost:8000/docs
echo.
echo Press CTRL+C to stop the server
echo ========================================
echo.

uvicorn backend:app --reload --host 0.0.0.0 --port 8000
