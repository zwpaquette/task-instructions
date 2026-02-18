cmake_minimum_required(VERSION 3.22)
project(SSLProject VERSION 1.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Try to find OpenSSL and zlib (will fail without proper configuration)
find_package(OpenSSL REQUIRED)
find_package(ZLIB REQUIRED)

# Library: crypto_utils
add_library(crypto_utils
    src/crypto_utils.cpp
    src/crypto_utils.h
)

target_include_directories(crypto_utils PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/src
)

target_link_libraries(crypto_utils
    OpenSSL::SSL
    OpenSSL::Crypto
    ZLIB::ZLIB
)

# Executable: main application
add_executable(ssl_app src/main.cpp)

target_link_libraries(ssl_app
    crypto_utils
)

# Enable testing
enable_testing()

# Test executable
add_executable(test_crypto tests/test_crypto.cpp)

target_link_libraries(test_crypto
    crypto_utils
)

add_test(NAME CryptoTests COMMAND test_crypto)
