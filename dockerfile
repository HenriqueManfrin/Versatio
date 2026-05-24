# Use a slim Python base image
FROM python:3.11

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Expose port 3000
EXPOSE 3000

# Use Uvicorn to run the app; '--proxy-headers' is critical if behind a load balancer
CMD uvicorn main:app --host 0.0.0.0 --port 3000 --proxy-headers
