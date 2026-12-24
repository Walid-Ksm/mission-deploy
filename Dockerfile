FROM python:3.12-slim

WORKDIR /app
COPY requirements.txt .
# TODO: Install the Python dependencies.
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
EXPOSE 5000
# TODO: Set the command that starts the application.
CMD ["python", "app.py"]

ENV HOST=0.0.0.0