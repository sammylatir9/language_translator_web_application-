# Use Python image
FROM python:3.10

# Set working directory
WORKDIR /app

# Copy files
COPY . /app

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create audio folder
RUN mkdir -p audio

# Expose port
EXPOSE 7860

# Run Flask app
CMD ["python", "server.py"]