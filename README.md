# # Task Manager API

A simple REST API built using Python, FastAPI, and SQLite to manage daily tasks. This project supports creating, viewing, updating, deleting, and searching tasks.

### Features

- Create a new task
- Get all tasks
- Get a task by ID
- Update an entire task
- Partially update a task
- Delete a task
- Search tasks by title
- Filter tasks by completion status
- Automatic data validation using Pydantic schemas
- Store task information in an SQLite database

### Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- Postman
- Git and GitHub

## Project Structure

'''text
task-management-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── tests/
│   └── test_tasks.py
│
├── requirements.txt
├── .gitignore
└── README.md
'''

### Installation and Setup

### 1. Clone the repository

'''bash
git clone YOUR_GITHUB_REPOSITORY_URL
'''

### 2. Navigate to the project folder

'''bash
cd task-management-api
'''

### 3. Create a virtual environment

'''bash
python -m venv .venv
'''

### 4. Activate the virtual environment

For Windows PowerShell:

'''powershell
.venv\Scripts\Activate.ps1
'''

### 5. Install dependencies

'''bash
pip install -r requirements.txt
'''

### Run the Application

Start the FastAPI server:

,,,bash
uvicorn app.main:app --reload
,,,

The application will run at:

http://127.0.0.1:8000

### API Documentation

FastAPI automatically generates interactive API documentation.

Open:

http://127.0.0.1:8000/docs

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{task_id}` | Get a task by ID |
| PUT | `/tasks/{task_id}` | Update a complete task |
| PATCH | `/tasks/{task_id}` | Partially update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |
| GET | `/tasks/search?keyword=Python` | Search tasks by title |

You can also filter tasks:

```text
GET /tasks?completed=true
```

## Example Request

### Create a Task

**POST** `/tasks`

Request Body:

```json
{
    "title": "Learn Python",
    "description": "Practice FastAPI and REST APIs",
    "completed": false
}
```

Example Response:

```json
{
    "id": 1,
    "title": "Learn Python",
    "description": "Practice FastAPI and REST APIs",
    "completed": false
}
```

## Database

This project uses SQLite to store task information.

The database table contains:

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Unique task ID |
| title | TEXT | Task title |
| description | TEXT | Task description |
| completed | BOOLEAN | Task completion status |

The database file `tasks.db` is created automatically when the application starts.

## Data Validation

Pydantic schemas are used to validate incoming and outgoing data.

- `TaskCreate`: Validates new task data.
- `TaskUpdate`: Validates partial task updates.
- `Task`: Defines the task response structure.

Invalid input data is automatically rejected by FastAPI.

## Testing

API endpoints can be tested using Postman.

Test the following operations:

1. Create a task.
2. Retrive all tasks.
3. Retrieve a task by ID.
4. Update a task using PUT.
5. Partially update a task using PATCH.
6. search for task.
7. Delete a task.

## Future Improvements

- User authentication
- User-specific tasks
- Better Error Handling
- Automated testing with Pytest
- Deployment to a cloud platform

## Author

Developed as a Python and FastAPI learning project.
.\.venv\Scripts\Activate.ps1
uvicorn main:app --reload

user authentication 
user-specific tasks
better error handling
automated testing with pytest
deployment to a cloud platform 

Create an task 
Retrieve all the tasks 
Retrieve a task by their Id
Update the  tasks by PUT
Partially updating the task by patch
Remove all te tasks by task id using Delete 


