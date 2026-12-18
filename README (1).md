# 🍽️ Restaurant Management System

A simple **Restaurant Management System** built with **Python, FastAPI, and Streamlit**. This application allows users to manage a restaurant's menu through an interactive web interface.

## 📌 Project Overview

The project has two main components:

- **Backend:** A REST API developed using FastAPI to manage menu items.
- **Frontend:** A Streamlit web application that communicates with the API and provides an easy-to-use interface.

Menu data is stored in a temporary in-memory Python list.

## ✨ Features

- **View Menu:** Display all available menu items.
- **Add Item:** Add a new menu item with its ID, name, category, price, and availability.
- **Update Item:** Modify an existing menu item.
- **Delete Item:** Remove a menu item using its ID.
- **Duplicate ID Validation:** Prevent adding an item with an ID that already exists.
- **API Error Handling:** Return appropriate errors when an item is not found or an ID is duplicated.

## 🛠️ Technologies Used

- Python
- FastAPI
- Streamlit
- Requests
- Pydantic
- Uvicorn

## 📁 Project Structure

```text
Restaurant-Management-System/
│
├── app.py          # Streamlit frontend
├── main.py         # FastAPI backend
└── README.md       # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY-NAME.git
```

### 2. Navigate to the project folder

```bash
cd Restaurant-Management-System
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**macOS / Linux**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install fastapi uvicorn streamlit requests pydantic
```

## 🚀 How to Run the Project

Run the backend and frontend in **two separate terminals**.

### Terminal 1: Start the FastAPI backend

```bash
uvicorn main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### Terminal 2: Start the Streamlit frontend

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal (usually `http://localhost:8501`) in your browser.

## 🔗 API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/Restaurant_Management_System` | Retrieve all menu items |
| POST | `/Restaurant_Management_System` | Add a new menu item |
| PUT | `/Restaurant_Management_System/{item_id}` | Update an existing menu item |
| DELETE | `/Restaurant_Management_System/{item_id}` | Delete a menu item |

### Menu Item Data Format

```json
{
  "Item_ID": 7,
  "Item_Name": "Veg Noodles",
  "Category": "Main Course",
  "Price": 150.0,
  "Availability": "Available"
}
```

### Available Categories

- Starter
- Main Course
- Dessert
- Beverage

### Availability Options

- Available
- Not Available

## 📝 Important Notes

- The backend currently uses an in-memory list as temporary storage.
- Menu changes are not permanent and will be lost when the backend restarts.
- The frontend expects the FastAPI backend to be available at `http://127.0.0.1:8000`.
- This project is intended as a simple demonstration of frontend and backend integration using Python.

## 🔮 Future Improvements

- Integrate a database such as MySQL, PostgreSQL, or SQLite.
- Add user authentication and role-based access.
- Improve input validation and display API error messages in the frontend.
- Add search and filtering for menu items.
- Add order and billing management.

## 👩‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/YOUR-USERNAME)

---

⭐ If you find this project useful, consider giving the repository a star!
