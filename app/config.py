import os

APP_NAME = "Cloud Native Monitoring Platform"

HOST = os.getenv("HOST", "0.0.0.0")

PORT = int(os.getenv("PORT", 5000))