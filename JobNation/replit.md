# Job Nation - Web-Based Job Portal

## Overview

Job Nation is a Flask-based web application that serves as a comprehensive job portal connecting job seekers with employers. The platform provides two distinct user experiences: job seekers can browse and apply for positions, while employers can post jobs and manage applications. The system features user authentication, profile management, job posting/application workflows, and document handling capabilities including PDF generation and resume uploads.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework**: Flask web framework with modular blueprint architecture
- **Database**: SQLite with SQLAlchemy ORM for data persistence
- **Authentication**: Flask-Login for session management with dual user types (User/Admin) using prefixed IDs
- **File Handling**: Secure file upload system for resume attachments with size and type validation
- **Routing**: Organized into separate blueprint modules (auth, user, admin, forgot_password) for maintainability

### Database Design
- **User Model**: Stores job seeker information including username, email, password hash, skills, and creation timestamp
- **Admin Model**: Manages employer accounts with organization details and job posting relationships
- **Job Model**: Contains job postings with full details (title, company, location, salary, description, requirements)
- **Application Model**: Links users to jobs with application status tracking and admin responses
- **Relationships**: One-to-many between Admin-Jobs and User-Applications, many-to-many through Application model

### Frontend Architecture
- **Template Engine**: Jinja2 with base template inheritance for consistent UI
- **Styling**: Custom CSS with gradient backgrounds, hover effects, and responsive design
- **User Interface**: Separate admin and user template directories with role-specific dashboards
- **Interactivity**: JavaScript for flash message handling, form validation, and dynamic content updates

### Security Measures
- **Password Security**: Werkzeug password hashing for secure credential storage
- **Email Validation**: Gmail-only registration with server-side validation
- **Session Management**: Role-based access control with decorator functions
- **File Security**: Secure filename handling and upload restrictions

### Key Features
- **Dual Authentication**: Separate login flows for job seekers and employers
- **Job Management**: Full CRUD operations for job postings with status management
- **Application Workflow**: Complete application process from submission to admin response
- **Profile Management**: User and admin profile updates (excluding password changes)
- **Password Recovery**: Forgot password functionality for both user types
- **Document Generation**: PDF export capability for job listings
- **Dashboard Analytics**: Statistics and recent activity tracking for both user types

## External Dependencies

### Python Libraries
- **Flask**: Core web framework and extensions (SQLAlchemy, Login)
- **Werkzeug**: Security utilities for password hashing and file handling
- **email-validator**: Email format validation
- **ReportLab**: PDF generation for job listings and documents

### Database
- **SQLite**: Lightweight file-based database for data storage
- **SQLAlchemy**: ORM for database operations and model relationships

### Frontend Assets
- **Custom CSS**: No external CSS frameworks, custom styling with gradient effects
- **Vanilla JavaScript**: No external JS libraries, custom functionality for UI interactions

### Development Tools
- **DB Browser for SQLite**: Database management and inspection tool
- **File Upload System**: Local file storage for resume attachments

### API Integrations
- **Email Validation**: Server-side email verification (currently simplified for Gmail domains)
- **PDF Generation**: Server-side document creation for job postings