# FastAPI-Learn

A simple FastAPI application for learning and building REST APIs with Python.

## Features

- GET `/posts` - Retrieve all posts
- POST `/posts` - Create a new post

## Post Model

Each post contains:
- `title` (str) - Post title
- `content` (str) - Post content
- `published` (bool) - Published status (default: True)
- `ranking` (int, optional) - Post ranking

## Run the App

```bash
uvicorn main:app --reload
```

## API Documentation

Visit `http://127.0.0.1:8000/docs` for interactive Swagger UI documentation.