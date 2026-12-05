# Day 35 — Automated Testing

## Objective

To understand automated testing techniques and implement a reliable testing system for the existing Django application. The Main Django Project already has its frontend and backend connected. The objective is to test existing models, views, API endpoints, authentication, authorization, and application functionality to identify errors and ensure reliable application behavior.

## Topics Covered

- Unit, integration and end-to-end testing
- Django TestCase and pytest
- Test fixtures and factories
- Mocking external services
- API testing
- Authentication and authorization tests
- Regression testing
- Coverage reports
- Property-based testing introduction
- Basic performance testing

## Practical Tasks

- Write automated tests for existing Django models.
- Test application views and their responses.
- Test API endpoints for successful and unsuccessful requests.
- Test valid and invalid input data.
- Verify authentication and authorization functionality.
- Test permission failures and unauthorized access.
- Use Django TestCase and explore pytest for writing tests.
- Use fixtures or factories to prepare test data.
- Mock external services where required.
- Generate and analyze a test coverage report.
- Perform basic performance testing on selected endpoints.
- Identify and fix issues discovered during testing.

## Project Work

Establish a reliable automated test suite for the existing Main Django Project by:

- Creating organized test cases for application modules.
- Testing employee, project, and task models.
- Testing views and API endpoints.
- Verifying CRUD operations and input validation.
- Testing login, logout, authentication, and role-based permissions.
- Checking unauthorized access and error responses.
- Adding regression tests for previously identified issues.
- Generating test coverage reports.
- Improving application reliability through automated testing.

## Existing Project Structure

The Main Django Project already contains its frontend and backend implementation.

Day 35 focuses on testing the existing application rather than creating a new project or rebuilding the frontend and backend.

All practical test cases and testing configurations will be implemented in the existing Main Django Project. The Day 35 folder will contain daily learning documentation and related notes.

## Technologies Used

- Python
- Django
- Django REST Framework
- Django TestCase
- pytest
- pytest-django
- Factory Boy / Test Fixtures
- Mocking
- Coverage.py
- JavaScript
- SQLite / MySQL
- VS Code