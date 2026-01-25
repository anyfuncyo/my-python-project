# 1. Use an official Python runtime as a parent image
FROM python:3.9-slim

# 2. Set the working directory in the container
WORKDIR /app

# 3. Copy the requirements file into the container
COPY requirements.txt .

# 4. Install the needed packages
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of the app code into the container
COPY . .

# 6. Tell Docker which port the container listens on
EXPOSE 5000

# 7. Define the command to run the app
CMD ["python", "app.py"]
