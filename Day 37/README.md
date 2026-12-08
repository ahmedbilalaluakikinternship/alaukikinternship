# Day 37 — Background Jobs, Redis and Celery

## Objective

To understand background task processing using Redis and Celery in Django applications. The existing Main Django Project already has its frontend and backend connected. The objective is to improve the existing application by handling time-consuming tasks in the background, sending automatic task reminder emails, scheduling recurring jobs, and managing task failures and retries.

## Topics Covered

- Background task processing
- Redis fundamentals
- Celery workers and task queues
- Scheduling recurring tasks
- Retries and failure handling
- Idempotency and duplicate execution
- Email notifications
- Cache use cases

## Practical Tasks

- Configure Redis as a message broker for Celery.
- Integrate Celery with the existing Django project.
- Create and configure background tasks.
- Implement background task reminder emails.
- Schedule recurring tasks using Celery Beat.
- Configure task retries and failure handling.
- Understand idempotency and prevent duplicate task execution.
- Use background processing for time-consuming operations.
- Explore Redis caching for suitable application data.
- Test background tasks and verify their execution.

## Project Work

Add background notifications and reminders to the existing Main Django Project by:

- Integrating Redis and Celery with the existing Django application.
- Creating background tasks for employee and task-related notifications.
- Sending automatic task reminder emails.
- Scheduling recurring reminder jobs.
- Handling failed tasks using retry mechanisms.
- Preventing duplicate notification execution.
- Improving application responsiveness through background processing.
- Using Redis caching where appropriate.
- Ensuring reliable execution of background jobs.

## Existing Project Structure

The Main Django Project already contains its frontend and backend implementation.

Day 37 focuses on extending the existing application with background processing and automated notifications rather than creating a new project or rebuilding the frontend and backend.

All practical implementations will be performed in the existing Main Django Project. The Day 37 folder will contain daily learning documentation and related notes.

## Technologies Used

- Python
- Django
- Django REST Framework
- Celery
- Redis
- Celery Beat
- JavaScript
- Email Backend
- SQLite / MySQL
- VS Code