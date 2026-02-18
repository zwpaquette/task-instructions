FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# Install basic build tools
RUN apt-get update && apt-get install -y \
    build-essential=12.9ubuntu3 \
    cmake=3.22.1-1ubuntu1.22.04.2 \
    wget=1.21.2-2ubuntu1 \
    perl=5.34.0-3ubuntu1.3 \
    && rm -rf /var/lib/apt/lists/*

# Build and install zlib to /opt/extra/zlib
RUN wget https://zlib.net/fossils/zlib-1.2.11.tar.gz && \
    tar -xzf zlib-1.2.11.tar.gz && \
    cd zlib-1.2.11 && \
    ./configure --prefix=/opt/extra/zlib && \
    make && \
    make install && \
    cd .. && \
    rm -rf zlib-1.2.11 zlib-1.2.11.tar.gz

# Build and install OpenSSL to /opt/extra/openssl
RUN wget https://www.openssl.org/source/openssl-3.0.2.tar.gz && \
    tar -xzf openssl-3.0.2.tar.gz && \
    cd openssl-3.0.2 && \
    ./config --prefix=/opt/extra/openssl --openssldir=/opt/extra/openssl && \
    make && \
    make install && \
    cd .. && \
    rm -rf openssl-3.0.2 openssl-3.0.2.tar.gz

# Copy the CMake project
COPY app/ssl_project /app/ssl_project

WORKDIR /app

CMD ["/bin/bash"]
