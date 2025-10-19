# Recruitment Visualization System

## Overview
The Recruitment Visualization System is a web-based application designed to enhance the recruitment process through data visualization and intelligent job matching. Built on the Django framework, this system aims to provide a comprehensive platform for job seekers and employers to interact efficiently.

## Features
- **User Authentication**: Secure registration and login functionalities for users.
- **User Profile Management**: Users can manage their skills, salary expectations, and personal information.
- **Job Matching**: Advanced algorithms to match job seekers with suitable job openings based on their profiles.
- **Data Collection**: Tools for uploading and cleaning recruitment data.
- **Data Visualization**: Interactive dashboards and charts to analyze job market trends, salary distributions, and skill demands.
- **Admin Management**: Administrative tools for managing users and overseeing the system's operations.

## Technologies Used
- **Backend**: Django 3.2.25
- **Database**: MySQL 8.0
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap
- **Data Processing**: Pandas, Matplotlib
- **Data Visualization**: Chart.js

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd recruitment-visualization-system
   ```
3. Install the required packages:
   ```
   pip install -r docs/requirements.txt
   ```
4. Set up the database and apply migrations:
   ```
   python manage.py migrate
   ```
5. Run the development server:
   ```
   python manage.py runserver
   ```

## Usage
- Access the application at `http://127.0.0.1:8000/`.
- Register for an account or log in to access personalized features.
- Upload data for analysis and view visualizations on the dashboard.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.

## Acknowledgments
- Thanks to the Django community for their continuous support and development of this powerful framework.
- Special thanks to all contributors who have helped improve this project.