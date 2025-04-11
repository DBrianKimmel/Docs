# Name: Dockerfile
# Updated: 2023-02-05

# Step-01
# We start with a Ubuntu distribution Linux system.
FROM ubuntu:latest

# Step-02
# Our environment for this container
ENV TZ=America/New_York \
    LANG=en_US.UTF-8 \
    LC_ALL=en_US.UTF-8

# Step-03
# Install needed software
RUN apt-get update \
    && apt-get install -y \
        curl \
        git-core \
        gnupg \
        nano \
        sudo \
        wget
        # locales \
        # nodejs \
        # npm \
        # fonts-powerline \
    # && locale-gen en_US.UTF-8

RUN adduser --quiet --disabled-password --shell /bin/bash --home /home/devuser --gecos "User" devuser \
    && echo "devuser:p@ssword1" | chpasswd \
    && usermod -aG sudo devuser

# Step-03
#ADD scripts/installthemes.sh /home/devuser/installthemes.sh
ADD *.py /srv


# Step-04
USER devuser

# Step-05

# Step-06
CMD ["python", "omada.py"]

### END DBK
