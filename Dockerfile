# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt /app/
# Install any dependencies
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project code into the container
COPY . /app/

# Define the command to run the application (using Gunicorn)
# Replace 'Guessing_Game.wsgi' with your actual project's WSGI path if different.
CMD ["python", "-m", "gunicorn", "--bind", "0.0.0.0:8000", "Guessing_Game.wsgi"]