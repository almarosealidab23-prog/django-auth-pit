 Go to your terminal, activate your virtual environment, and run this command to create the requirements.txt file. This is required for the setup instructions to work.
 pip freeze > requirements.txt

After you run that command, add and commit the new file to GitHub:
git add requirements.txt
git commit -m "Add project dependencies"
git push  

**First, a quick but important step:** Go to your terminal, activate your virtual environment, and run this command to create the `requirements.txt` file. This is *required* for the setup instructions to work.

```bash
pip freeze > requirements.txt
```

After you run that command, **add and commit** the new file to GitHub:

```bash
git add requirements.txt
git commit -m "Add project dependencies"
git push
```

-----

Now, create a new file named `README.md` in your project's root folder and paste all the text below into it.

-----
# Django User Authentication API

This is a complete Django REST Framework API for the Programming Iteration Task (PIT). It provides a full authentication workflow using JSON Web Tokens (JWT).

The system includes:
* User Registration
* Email Verification (sends link to the console)
* User Login (Token Obtain)
* Token Refresh
* User Logout (Token Blacklist)
* A protected endpoint to test authentication

---

## Setup and Installation

To run this project locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/almarosealidab23-prog/django-auth-pit.git](https://github.com/almarosealidab23-prog/django-auth-pit.git)
    ```

2.  **Navigate to the project directory:**
    ```bash
    cd django-auth-pit
    ```

3.  **Create and activate a virtual environment:**
    * Windows:
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```
    * macOS/Linux:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

4.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Run the database migrations:**
    ```bash
    python manage.py migrate
    ```

6.  **Run the development server:**
    ```bash
    python manage.py runserver
    ```
    The API will be available at `http://127.0.0.1:8000/`.

---

## API Endpoints

The API documentation is also available via Swagger at `http://127.0.0.1:8000/api/schema/swagger/`.

### 1. Register User
Creates a new, inactive user account. An email verification link is printed to the console.

* **Endpoint:** `POST /api/auth/register/`
* **Request Body:**
    ```json
    {
      "username": "flores",
      "email": "flores@example.com",
      "password": "123",
      "password2": "123"
    }
    ```
* **Success Response:** `201 Created`

### 2. Verify Email
Activates a user's account. This endpoint is accessed via the link printed to the console during registration.

* **Endpoint:** `GET /api/auth/verify/<uid>/<token>/`
* **Description:** You must copy the link from the console, change `example.com` to `127.0.0.1:8000`, and open it in your browser.
* **Success Response:** `200 OK`
    ```json
    {
      "message": "Account successfully verified and activated! You can now log in."
    }
    ```

### 3. Login (Obtain Tokens)
Logs in an active user and returns their JWT access and refresh tokens.

* **Endpoint:** `POST /api/auth/token/`
* **Request Body:**
    ```json
    {
      "username": "new_user",
      "password": "password123"
    }
    ```
* **Success Response:** `200 OK`
    ```json
    {
      "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
    }
    ```

### 4. Access Protected Data
A sample endpoint that requires a valid `access` token to be provided in the header.

* **Endpoint:** `GET /api/auth/protected/`
* **Header:**
    ```
    Authorization: Bearer <your_access_token>
    ```
* **Success Response:** `200 OK`
    ```json
    {
      "message": "Hello, new_user! You are successfully authenticated."
    }
    ```
* **Error Response:** `401 Unauthorized`

### 5. Refresh Access Token
Obtains a new `access` token by providing a valid `refresh` token.

* **Endpoint:** `POST /api/auth/token/refresh/`
* **Request Body:**
    ```json
    {
      "refresh": "<your_refresh_token>"
    }
    ```
* **Success Response:** `200 OK`
    ```json
    {
      "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
      "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
    }
    ```

### 6. Logout (Blacklist Token)
Logs a user out by blacklisting their `refresh` token, invalidating the session.

* **Endpoint:** `POST /api/auth/token/blacklist/`
* **Request Body:**
    ```json
    {
      "refresh": "<your_refresh_token>"
    }
    ```
* **Success Response:** `200 OK`
````
