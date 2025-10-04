FROM alpine:latest


RUN apk update && apk add --no-cache python3 py3-pip ca-certificates openssl
# Update CA certificates
RUN update-ca-certificates

WORKDIR /app
COPY . /app

# Install  Python dependencies 
RUN pip3 install --break-system-packages -r requirements.txt 

# Run your application 

CMD ["python3", "openai_hugface.py"]