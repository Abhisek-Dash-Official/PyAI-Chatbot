# PyAI Chat 🤖 (1st YEAR REPO)

PyAI Chat is a modern, web-based AI chatbot application built with Django and powered by the Google Gemini API. It provides a clean and intuitive interface for users to interact with a AI assistant, featuring user authentication and chating.

## Features

- **User Authentication:** Secure user registration and login system.
- **AI Integration:** Real-time, intelligent conversations powered by the Google Gemini API.

---

## Screenshots

### SignUp page

![SignUp page](<Screenshot 2025-10-21 at 8.39.57 PM.png>)

<br/>

### Login Page

![login page](<Screenshot 2025-10-21 at 8.38.52 PM.png>)

<br/>

### Home Page

![page1](<Screenshot 2025-10-21 at 8.36.55 PM.png>)
![page2](<Screenshot 2025-10-21 at 8.37.33 PM.png>)

---

## Tech Stack

- **Backend:** Django, Python
- **Frontend:** HTML, TailwindCSS, JavaScript
- **AI:** Google Gemini API
- **Database:** SQLite (default)

---

## Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

- Python 3.8+
- Pip (Python package installer)
- Git
- pip install python-dotenv

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/Abhisek-Dash-Official/PyAI-Chatbot.git
    cd PyAI
    ```

2.  **Create and activate a virtual environment:**

    - On macOS/Linux:
      ```bash
      python3 -m venv venv
      source venv/bin/activate
      ```
    - On Windows:
      ```bash
      python -m venv venv
      .\venv\Scripts\activate
      ```

3.  **Set up environment variables:**
    Create a `.env` file in the project's root directory. Copy the contents of `.env.example` into it and fill in your credentials.

    **`.env.example`**

    ```env
    # Google Gemini API
    GEMINI_API_KEY='your-gemini-api-key'
    ```

4.  **Apply database migrations:**

    ```bash
    python manage.py migrate
    ```

5.  **Create a superuser (for admin access):**

    ```bash
    python manage.py createsuperuser
    ```

6.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```
    The application will be available at `http://127.0.0.1:8000/`.

---

## usage

1. Navigate to `http://127.0.0.1:8000/`.
2. Create an account or sign in.
3. Start Chatting.
4. Type your message in the input box and press Enter or click the Send button to interact with the AI.

---
