# 3rd Party API Data Fetch

A fast and lightweight **FastAPI** application designed to fetch, wrap, and serve data from a 3rd-party mock API ([{JSON} Placeholder](https://jsonplaceholder.typicode.com/)). It acts as an intermediary service, making it simple to retrieve posts and single post data programmatically.

---

## 🚀 Features

* **Fetch All Posts**: Retrieve the entire collection of posts from the 3rd-party API.
* **Fetch Single Post**: Query and retrieve a specific post by passing its unique integer ID.
* **Built-in Error Handling**: Automatically returns a `404 Not Found` response with helpful detail if the target API resource does not exist.
* **FastAPI Auto-Docs**: Instant interactive documentation at `/docs` (Swagger UI) or `/redoc`.

---

## 🛠️ Prerequisites & Installation

To run this project, you need **Python 3.7+** installed. Follow the steps below to set up your environment and install the required dependencies.

### 1. Install Dependencies
You can install all necessary packages using `pip`. Run the following command in your terminal:

```bash
pip install fastapi uvicorn requests
```

#### Package Details:
* **`fastapi`**: The modern web framework for building APIs with Python.
* **`uvicorn`**: A lightning-fast ASGI web server implementation for Python, used to serve the FastAPI app.
* **`requests`**: The standard Python HTTP library used to communicate with the 3rd-party API.

*(Optional)* If you are using a virtual environment (like the local `env` folder already present in the project directory), make sure it is activated before running the command:
* **Linux/macOS:** `source env/bin/activate`
* **Windows:** `env\Scripts\activate`

---

## 🚦 How to Run the Project

1. Open your terminal in the directory containing [main.py](file:///home/aditya/Desktop/Fast%20API/day%2028/main.py).
2. Start the Uvicorn development server:

```bash
uvicorn main:app --reload
```

* **`main`**: Refers to the filename `main.py` (minus the `.py` extension).
* **`app`**: Refers to the FastAPI instance declared inside `main.py` (`app = FastAPI()`).
* **`--reload`**: Enables auto-reload so the server restarts whenever you make changes to the code.

Once started, the application will be running locally at:
* **API Server:** `http://127.0.0.1:8000`
* **Interactive Docs (Swagger):** `http://127.0.0.1:8000/docs`
* **Alternative Docs (ReDoc):** `http://127.0.0.1:8000/redoc`

---

## 📡 API Endpoints Reference

### 1. Get All Posts
Fetches the full list of mock posts from the 3rd-party API.

* **Endpoint:** `GET /post`
* **Curl Example:**
  ```bash
  curl -X GET "http://127.0.0.1:8000/post"
  ```
* **Response Preview (JSON):**
  ```json
  [
    {
      "userId": 1,
      "id": 1,
      "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
      "body": "quia et suscipit\nsuscipit recusandae consequuntur..."
    },
    ...
  ]
  ```

---

### 2. Get Single Post by ID
Fetches a single post using its ID.

* **Endpoint:** `GET /post/{id}`
* **Path Parameter:** `id` (integer) - The unique ID of the post.
* **Curl Example:**
  ```bash
  curl -X GET "http://127.0.0.1:8000/post/1"
  ```
* **Response Preview (JSON):**
  ```json
  {
    "userId": 1,
    "id": 1,
    "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit",
    "body": "quia et suscipit\nsuscipit recusandae consequuntur..."
  }
  ```
* **Error Response (If ID does not exist):**
  * **Status Code:** `404 Not Found`
  * **Response Body:**
    ```json
    {
      "detail": "Post not found"
    }
    ```

---

## 🔍 How it Works Under the Hood

The implementation in [main.py](file:///home/aditya/Desktop/Fast%20API/day%2028/main.py) uses the standard `requests` library to fetch data from the JSONPlaceholder mock server:

1. **Request Received**: When you access `http://127.0.0.1:8000/post/1`, FastAPI triggers `get_post(id=1)`.
2. **External Fetch**: The function performs a GET request to `https://jsonplaceholder.typicode.com/posts/1` behind the scenes.
3. **Response Verification**:
   * If the external server returns `404`, FastAPI raises an `HTTPException(status_code=404, detail="Post not found")`.
   * Otherwise, the JSON content is returned directly back to the client.
