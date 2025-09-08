# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container at /app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the content of the src directory into the container at /app
COPY ./src /app

# Define the command to run the training script
# This is the entrypoint for the Vertex AI training job
CMD ["python", "train.py"]
