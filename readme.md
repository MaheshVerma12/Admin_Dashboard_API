This is a Flask REST API project. This project is a demo admin dashboard which exposes api for doing read, update and delete operations on the data of license stored on a remote database and the SQL
commands are executed via Trino (via the Trino Python client). There is also authentication where
the email and password of the user are stored as the profile to register the user and the user has to log in and get the access_token to access the endpoints. 

## API Endpoints

### Authentication

*   **Register User**
    *   **Method:** `POST`
    *   **URL:** `/api/v1/auth/register`
    *   **Request Body:**
        ```json
        {
            "email": "user@example.com",
            "password": "your_password"
        }
        ```

*   **Login User**
    *   **Method:** `POST`
    *   **URL:** `/api/v1/auth/login`
    *   **Request Body:**
        ```json
        {
            "email": "user@example.com",
            "password": "your_password"
        }
        ```

*   **Refresh Token**
    *   **Method:** `POST`
    *   **URL:** `/api/v1/auth/refresh`
    *   **Headers:** `Authorization: Bearer <refresh_token>`

### Licenses

*   **Fetch Licenses**
    *   **Method:** `GET`
    *   **URL:** `/api/v1/license/licenses?page=1&per_page=10`
    *   **Headers:** `Authorization: Bearer <access_token>`

*   **Update License**
    *   **Method:** `PUT`
    *   **URL:** `/api/v1/license/licenses/<license_id>`
    *   **Headers:** `Authorization: Bearer <access_token>`
    *   **Request Body:**
        ```json
        {
            "key": "value"
        }
        ```

*   **Delete License**
    *   **Method:** `DELETE`
    *   **URL:** `/api/v1/license/licenses/<license_id>`
    *   **Headers:** `Authorization: Bearer <access_token>`