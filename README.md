# Submission for Remarcable Take-Home Assignment

## Project Title: Inventory
## Description: Django based application shows inventory at a grocery store. Allows inventory to be searched by filters such as description, categories and tags. The 
<img width="1920" height="876" alt="Screenshot (8)" src="https://github.com/user-attachments/assets/62ec5029-97b9-48e9-9194-15519fdad3ac" />

## Getting Started

Follow these instructions to get a copy of the project running on your own environment.

### Prerequisites

Ensure you have the following installed before starting:
* **Language/Runtime:** Python (v3.12+), Django
* **Package Manager:** pip
* **Other Tools:** Sqlite3*, Git

*SQLite3 comes out of the box with Python so a download is not needed for this project.

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/sukhkhera/remarcable-take-home-assignment.git
   cd remarcable-take-home-assignment.git
   ```

2. **Install dependencies:**
   ```bash
   # Create a python virtual environment
   python -m venv .venv
   source .venv/Scripts/activate  # On Windows use: venv\Scripts\activate
   ```
   
   ```bash
   # Download dependencies
     pip install -r requirements.txt
   ```

### Configuration

1. **Apply Migrations**
   ```bash
   # Generate local database schema
     python manage.py migrate
   ```

### Running the Application

1. Start the local development server:
  ```bash
    python manage.py runserver
  ```
The app should now be running at `http://localhost:8000`.

