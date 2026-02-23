"""WSGI entry point for the application"""
import os
from src.app import create_app

app = create_app()

if __name__ == "__main__":
    app.run()
