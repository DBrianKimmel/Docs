# Name: Dockerfile
# Updated: 2023-02-08

# Step-01
# We start with a Ubuntu distribution Linux system.
FROM ubuntu:latest

# Step-02
# Add the necessary additional software packages
RUN apt-get update \
    && apt-get install -y \
        curl \
        nano \
        sudo \
        wget \
        python3-pip

# Step-03
WORKDIR /omada-app/

# Step-04
# Add our app to the contaner
ADD . /omada-app/

# Step-05
# Add the required python packages
RUN pip install --no-cache-dir -r requirements.txt

# Step-06
COPY /config /config

# Step-07
# Expose the web server port
EXPOSE 5000

# Step-08
VOLUME ["/config", "/data", "/logs"]

# Step-99
# Run the app
CMD ["python3", "runserver.py"]

### END DBK
