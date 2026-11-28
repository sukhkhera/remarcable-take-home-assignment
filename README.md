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
   cd remarcable-take-home-assignment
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

### Running the Application

1. Start the local development server:
  ```bash
    cd myproject
    python manage.py runserver
  ```
The app should now be running at `http://localhost:8000`.

## AI Usage
- In accordance with the AI policy listed on https://you.ashbyhq.com/remarcable-inc/assignment/fbc766f9-a4f5-4aaf-af3d-1fa639e902c4, I have listed below the scenarios in which AI was used to help complete the project:

   1. Used to generate the sample data with a prompt on ChatGPT. `Create sample data for a django project with 5 categories, 10 tags and 20 products for a grocery store that have relationships`
   2. Used for styling the application to make it look nicer as the requirement within the assignment listed it as not important. 
