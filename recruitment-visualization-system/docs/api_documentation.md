# API Documentation for Recruitment Visualization System

## Overview
This document provides an overview of the API endpoints available in the Recruitment Visualization System. The API is designed to facilitate interaction with the system's functionalities, including user authentication, job matching, data collection, and data visualization.

## Base URL
The base URL for all API endpoints is:
```
http://<your-domain>/api/
```

## Authentication API

### User Registration
- **Endpoint:** `/auth/register/`
- **Method:** `POST`
- **Request Body:**
  ```json
  {
    "username": "string",
    "password": "string",
    "email": "string",
    "phone_number": "string"
  }
  ```
- **Response:**
  - **201 Created:** User registered successfully.
  - **400 Bad Request:** Validation errors.

### User Login
- **Endpoint:** `/auth/login/`
- **Method:** `POST`
- **Request Body:**
  ```json
  {
    "username": "string",
    "password": "string"
  }
  ```
- **Response:**
  - **200 OK:** Login successful, returns user token.
  - **401 Unauthorized:** Invalid credentials.

## User Profile API

### Get User Profile
- **Endpoint:** `/user/profile/`
- **Method:** `GET`
- **Headers:** 
  - `Authorization: Token <user_token>`
- **Response:**
  - **200 OK:** Returns user profile data.
  - **401 Unauthorized:** Invalid token.

### Update User Profile
- **Endpoint:** `/user/profile/update/`
- **Method:** `PUT`
- **Headers:** 
  - `Authorization: Token <user_token>`
- **Request Body:**
  ```json
  {
    "skills": ["string"],
    "salary_expectation": {
      "min": "number",
      "max": "number"
    },
    "personal_info": "string"
  }
  ```
- **Response:**
  - **200 OK:** Profile updated successfully.
  - **400 Bad Request:** Validation errors.

## Job Matching API

### Get Job Recommendations
- **Endpoint:** `/job/match/`
- **Method:** `POST`
- **Headers:** 
  - `Authorization: Token <user_token>`
- **Request Body:**
  ```json
  {
    "skills": ["string"],
    "location": "string"
  }
  ```
- **Response:**
  - **200 OK:** Returns a list of job recommendations.
  - **401 Unauthorized:** Invalid token.

## Data Collection API

### Upload Data
- **Endpoint:** `/data/upload/`
- **Method:** `POST`
- **Headers:** 
  - `Authorization: Token <user_token>`
- **Request Body:** (form-data)
  - `file`: CSV or Excel file containing job data.
- **Response:**
  - **201 Created:** Data uploaded successfully.
  - **400 Bad Request:** Invalid file format.

## Data Visualization API

### Get Job Analysis
- **Endpoint:** `/visualization/job-analysis/`
- **Method:** `GET`
- **Response:**
  - **200 OK:** Returns job analysis data in JSON format.

### Get Skill Analysis
- **Endpoint:** `/visualization/skill-analysis/`
- **Method:** `GET`
- **Response:**
  - **200 OK:** Returns skill analysis data in JSON format.

## Error Handling
All API responses will include an appropriate HTTP status code and a message indicating the success or failure of the request. 

## Conclusion
This API documentation serves as a guide for developers to interact with the Recruitment Visualization System. For further details, please refer to the source code and additional documentation provided within the project.