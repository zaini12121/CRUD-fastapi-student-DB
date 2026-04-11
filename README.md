# Student Database API - SMIT Assignment 🎓

Welcome to my **Student Database API** project! This is my **first database project** and serves as an assignment for **SMIT (Saylani Mass IT Training)**. 

This project is a fully functional backend API built with **FastAPI** to manage a student database using **CRUD** (Create, Read, Update, Delete) operations. 

## 🚀 Key Features

* **Create:** Add new students to the database.
* **Read:** Fetch the details of a single student or all students.
* **Update:** Modify the data of existing students.
* **Delete:** Remove student records from the database.

## 🛠️ Technology Stack

- **Framework:** [FastAPI](https://fastapi.tiangolo.com/) - A modern, fast, web framework for building APIs with Python.
- **ORM:** [SQLAlchemy](https://www.sqlalchemy.org/) - For database interactions.
- **Migrations:** [Alembic](https://alembic.sqlalchemy.org/en/latest/) - To handle database schema updates seamlessly.
- **Database:** Relational Database integration using SQLAlchemy.

## 📂 Project Structure

- `main.py`: Entry point of the FastAPI application defining all API endpoints (Routes).
- `models.py`: Contains the SQLAlchemy database models (Tables).
- `schemas.py`: Pydantic models for data validation and serialization.
- `database.py`: Database connection setup and session management.
- `alembic/`: Directory containing all database migration versions and environment configurations.
- `.env`: Environment variables (API Keys, Database URLs), which are kept secure and excluded from git.

## ⚙️ How to Run This Project Locally

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd "student databaese"
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv env
   # On Windows:
   env\Scripts\activate
   # On Mac/Linux:
   source env/bin/activate
   ```

3. **Install dependencies:**
   Make sure to install FastAPI, Uvicorn, SQLAlchemy, Alembic, and your DB driver (e.g., psycopg2).
   ```bash
   pip install fastapi uvicorn sqlalchemy alembic python-dotenv
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory and add your database URL:
   ```env
   DATABASE_URL=your_database_connection_string
   ```

5. **Run Database Migrations:**
   Apply existing migrations to create tables in your database:
   ```bash
   alembic upgrade head
   ```

6. **Start the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```

7. **Test the API:**
   Once the server represents, open your browser and visit the Swagger UI documentation at:
   `http://127.0.0.1:8000/docs`

## 👨‍💻 Author

- **M ZAIN UL ABDIN**
- Student at **SMIT**

Feel free to explore the code, report issues, or suggest improvements!
