# FastAPI Practice Project

A simple REST API for book review service built with FastAPI framework.

## Purpose

This is a practice project to learn how FastAPI framework works.

## Features

- User authentication and authorization
- Book management (CRUD operations)
- Review system
- Tag system
- Email functionality
- Redis caching
- Dependency Injection
- Middleware
- Background Tasks
- API Testing

## Tech Stack

- FastAPI
- SQLModel (SQLAlchemy)
- PostgreSQL
- Redis
- Alembic (migrations)
- JWT authentication

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Set up environment variables in `.env`
3. Run migrations: `alembic upgrade head`
4. Start server: `uvicorn src:app --reload`

## API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.
