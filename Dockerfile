# Start from the Python base image, recipe that Docker follows to create an image

FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy the requirements.txt file first for better caching
COPY requirements.txt .

# Install dependencies stated in requirements.txt, copies requirements.txt from project folder into /app/
RUN pip install -r requirements.txt

# Copy actual application code
COPY app.py .

# Expose the port that Flask runs on (5000) This declares that the container listens on port 5000, but doesn't actually publish the port'
EXPOSE 5000

# Command to run when container starts, this runs when you start a container from this image. Uses exec form (JSON array) which is preferred over shell form
CMD ["python", "app.py"]
