# 1. Start from an official Python image
FROM python:3.10-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the requirements file and install libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the rest of your app's code into the container
COPY . .

# 5. Expose the port that the app runs on
EXPOSE 5000

# 6. Command to run the app using Gunicorn (a production server)
# We run init_db() first to make sure the table exists
CMD ["sh", "-c", "python -c 'from app import init_db; init_db()' && gunicorn --bind 0.0.0.0:5000 app:app"]