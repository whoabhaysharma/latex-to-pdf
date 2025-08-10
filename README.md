# LaTeX to PDF Lambda Container

This project provides a containerized AWS Lambda function that converts LaTeX code into a PDF file.

## Files

- `Dockerfile`: Defines the container for the Lambda function.
- `requirements.txt`: Lists Python dependencies.
- `app.py`: Contains the Lambda handler and Flask application.
- `.dockerignore`: Specifies files to ignore when building the Docker image.

## Usage

1. Build the Docker image:
   ```bash
   docker build -t latex-to-pdf .
   ```

2. Run the container locally:
   ```bash
   docker run -p 5000:5000 latex-to-pdf
   ```

3. Send a POST request with LaTeX code to `http://localhost:5000/generate-pdf`:
   ```bash
   curl -X POST -d "<LaTeX code>" http://localhost:5000/generate-pdf --output output.pdf
   ```

## Deployment

Deploy the container to AWS Lambda using the AWS CLI or AWS Management Console.
