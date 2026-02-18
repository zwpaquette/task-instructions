#!/bin/bash
# CANARY_STRING_PLACEHOLDER

set -e  # Exit immediately if any command fails

echo "=========================================="
echo "Fixing CMake OpenSSL and zlib Build"
echo "=========================================="

# Navigate to project directory
cd /app/ssl_project

# Set CMAKE_PREFIX_PATH to help CMake find libraries
export CMAKE_PREFIX_PATH=/opt/extra/openssl:/opt/extra/zlib:$CMAKE_PREFIX_PATH

# Set library path for runtime linking
export LD_LIBRARY_PATH=/opt/extra/openssl/lib64:/opt/extra/zlib/lib:$LD_LIBRARY_PATH

# Clean any previous build
rm -rf build_debug build_release

# Configure and build Debug version
echo "Building Debug configuration..."
cmake -B build_debug -DCMAKE_BUILD_TYPE=Debug
cmake --build build_debug

# Configure and build Release version
echo "Building Release configuration..."
cmake -B build_release -DCMAKE_BUILD_TYPE=Release
cmake --build build_release

# Verify the Debug binary links against /opt/extra libraries
echo "Checking library linkage for Debug build..."
ldd build_debug/ssl_app | grep -q "/opt/extra/openssl" || {
    echo "ERROR: Debug binary not linked against /opt/extra/openssl"
    exit 1
}
ldd build_debug/ssl_app | grep -q "/opt/extra/zlib" || {
    echo "ERROR: Debug binary not linked against /opt/extra/zlib"
    exit 1
}
echo "Debug library linkage verified"

# Verify the Release binary links against /opt/extra libraries
echo "Checking library linkage for Release build..."
ldd build_release/ssl_app | grep -q "/opt/extra/openssl" || {
    echo "ERROR: Release binary not linked against /opt/extra/openssl"
    exit 1
}
ldd build_release/ssl_app | grep -q "/opt/extra/zlib" || {
    echo "ERROR: Release binary not linked against /opt/extra/zlib"
    exit 1
}
echo "Release library linkage verified"

# Run tests for Debug build
echo "Running Debug tests..."
cd build_debug
ctest --output-on-failure
cd ..

# Run tests for Release build
echo "Running Release tests..."
cd build_release
ctest --output-on-failure
cd ..

# Run the Release application and save output
echo "Running Release application..."
./build_release/ssl_app > /app/verification_output.txt

echo "Build, tests, and verification complete!"
cat /app/verification_output.txt
