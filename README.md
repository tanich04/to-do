# Productivity Task Manager 📈

This is a full-stack web application designed to help users manage their daily tasks, track their productivity, and gain insights through data visualization. The application is built using Python with the Flask framework and uses SQLAlchemy for database management.

## ✨ Features

- **Task Management**: A simple and intuitive interface to add, view, update, and delete tasks.
- **Priority & Due Dates**: Assign priorities (High, Medium, Low) and due dates to organize your work effectively.
- **Dynamic Status Updates**: Easily change a task's status (To Do, In Progress, Done) with a simple dropdown.
- **Productivity Dashboard**: A dedicated dashboard that provides visual insights into your task management habits.
  - **Task Status Breakdown**: A bar chart showing the distribution of your tasks by status (To Do, In Progress, Done).
  - **Task Priority Breakdown**: A bar chart visualizing the number of tasks for each priority level (High, Medium, Low).

## 🚀 Getting Started

Follow these steps to set up and run the application on your local machine.

### Prerequisites

You'll need Python 3.8+ and `pip` installed.

### 1. Clone the repository

First, clone this GitHub repository to your local machine:
```bash
git clone https://github.com/tanich04/to-do
cd to-do
```

2. Set up the Python Environment
It's highly recommended to use a virtual environment to manage project dependencies.

# Create a virtual environment
```bash
python -m venv venv
```
# Activate the virtual environment
# On Windows:
```bash
venv\Scripts\activate
```
# On macOS/Linux:
```bash
source venv/bin/activate
```
3. Install Dependencies
Install all the required Python libraries using the requirements.txt file:
```bash
pip install -r requirements.txt
```
4. Run the Application
Start the Flask development server:

```bash

flask run
```
You can now access the application by opening your web browser and navigating to http://127.0.0.1:5000.

📂 Project Structure
The project follows a standard Flask directory structure:

to-do/
├── instance/                 # Database file is stored here
│   └── tasks.db
├── static/                   # Static files like CSS and images
│   └── styles.css
├── templates/                # HTML template files
│   ├── dashboard.html
│   └── index.html
├── .gitignore                # Files and folders to be ignored by Git
├── app.py                    # The main Flask application file
└── requirements.txt          # Project dependencies