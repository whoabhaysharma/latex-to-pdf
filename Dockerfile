FROM public.ecr.aws/lambda/python:3.10

# Install TeX Live
RUN yum -y install texlive texlive-latex texlive-collection-latexrecommended texlive-collection-fontsrecommended && \
    yum clean all

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy function code
COPY app.py .

# Set the Lambda handler
CMD ["app.handler"]
