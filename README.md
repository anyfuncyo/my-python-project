# Runninf sample python app in Docker

## Run Docker
- Navigate to the project root where the Dockerfile is and run: 
    ```
    # build with cache
    docker-compose up

    # Force create new image and container
    docker-compose up --build --force-recreate

    ```
- If successful, you should see programme running in http://localhost:5001/
- To stop Docker, run 
    ```
    # stops containers and removes networks
    docker compose down

    # wipe database as well
    docker compose down -v
    ```

