# Day 34 — Web Application Security

## Objective

To understand web application security concepts and identify common security vulnerabilities in Django applications. The existing Main Django Project already has its frontend and backend connected. The objective is to review the existing application, test its security controls, identify potential vulnerabilities, and fix security issues to make the application safer and more reliable.

## Topics Covered

- OWASP Top 10 overview
- SQL injection and parameterized queries
- Cross-site scripting (XSS)
- CSRF and CORS
- Broken access control
- Password and secret management
- Secure cookies and HTTPS
- File upload validation
- Rate limiting and abuse prevention
- Dependency vulnerability checks

## Practical Tasks

- Perform a security review of the existing Main Django Project.
- Review the application for common OWASP Top 10 security risks.
- Check database queries for SQL injection vulnerabilities.
- Review input handling and output escaping to prevent XSS.
- Verify CSRF protection and understand the difference between CSRF and CORS.
- Test role-based permissions and restricted resource access.
- Review password handling and secret management practices.
- Check secure cookie settings and HTTPS-related configurations.
- Test file upload validation, file types, and size restrictions.
- Review rate limiting and abuse prevention mechanisms.
- Check project dependencies for known security vulnerabilities.
- Review environment variables and Django security settings.

## Project Work

Fix identified security issues in the existing Main Django Project by:

- Reviewing and improving application security configurations.
- Strengthening authentication and role-based authorization.
- Preventing unauthorized access to restricted pages and API endpoints.
- Ensuring safe database query practices.
- Improving input validation and XSS protection.
- Verifying CSRF protection and secure cookie settings.
- Strengthening file upload validation and restrictions.
- Reviewing environment variables and removing exposed secrets.
- Applying suitable rate limiting and abuse prevention measures.
- Checking dependencies and addressing identified vulnerabilities.
- Testing the application after implementing security improvements.

## Existing Project Structure

The Main Django Project already contains its frontend and backend implementation.

Day 34 focuses on reviewing and securing the existing application rather than creating a new project or rebuilding the frontend and backend.

All practical implementations and security improvements will be performed in the existing Main Django Project. The Day 34 folder will contain daily learning documentation and related notes.

## Technologies Used

- Python
- Django
- Django REST Framework
- JavaScript
- HTML5
- CSS3
- Bootstrap
- Django Security Middleware
- SQL
- Environment Variables
- OWASP Security Guidelines
- Dependency Vulnerability Scanning Tools
- VS Code