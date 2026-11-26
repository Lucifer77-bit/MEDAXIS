import sys
import os

# Add root folder to sys.path so app, database, and models can be imported
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from app import app

# Vercel Serverless Function entry point
# Vercel's Python runtime invokes this WSGI callable for all matched routes
app = app
