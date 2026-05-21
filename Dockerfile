# Use Apify's official Python image with Playwright installed
FROM apify/actor-python-playwright:3.11

# Copy requirements.txt first and install Python dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files
COPY . ./

# Command to run the application when container starts
CMD ["python3", "main.py"]
