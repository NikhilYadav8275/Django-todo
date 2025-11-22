# Django To-Do App — REST API

This is a simple To-Do application built using Django and Django REST Framework.  
The project provides backend APIs to create, read, update, complete, and delete tasks.  

This backend can be connected to any frontend like React, Angular, Vue, or mobile apps.

This is a simple To-Do application built using Django and Django REST Framework.
The project provides backend APIs to create, read, update, complete, and delete tasks.
This backend can be connected to any frontend like React, Angular, Vue, or mobile apps.

📖 What This Project Does

This project allows you to:

Add a new task

View all tasks

View only completed tasks

Update/edit a task

Mark a task as done

Mark a task as undone

Delete a task

Everything works through REST API endpoints that return data in JSON format.

🛠️ How The Project Works (Theoretical)
✔ 1. Model

The model represents the table stored in the database.
This project has a Task model that contains:

A task name

Whether the task is completed

When the task was created

The model defines what data the app stores.

✔ 2. Serializer

A serializer converts model data into JSON so the API can send it to a frontend.
It also checks incoming data to ensure it is valid before saving.

Example:
If a user sends a new task, the serializer verifies that the required fields exist.

✔ 3. Views

The view contains the main logic of the application.

Views decide:

How to show all tasks

How to create a task

How to edit a task

How to delete a task

How to mark done or undone

Views act like the “brain” of the API.

✔ 4. URLs

URLs map each API endpoint to a specific view.
When you open or call an endpoint, Django knows which view to run.

Example:
/tasks/ → Show all tasks
/tasks/5/mark_done/ → Mark task with ID 5 as completed

🌐 What The APIs Do (Simple Explanation)
View All Tasks

Shows every task stored in the database.

Create Task

Adds a new task when data is sent from a frontend.

Update Task

Allows editing a task name or completion status.

Delete Task

Removes a task permanently.

Mark Task As Done

Changes a task’s status from pending → completed.

Mark Task As Undone

Changes the task back from completed → pending.

All APIs send responses in JSON.

🚀 How To Run The Project (Beginner Friendly)

Install Python

Create a virtual environment

Install Django and DRF

Run migrations to create the database

Start the server

After running the server, you can view the API in your browser or test it using Postman.

📂 Project Use Case

This project is perfect for:

Learning Django REST Framework

Beginner backend development

Connecting to a simple frontend

Understanding basic CRUD operations

Practicing API development
