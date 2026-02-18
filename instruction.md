# Task: CMake OpenSSL and zlib Non-Standard Prefix Build

## Problem Description

You are given a CMake-based C++ project that fails to build because it cannot locate OpenSSL and zlib libraries. These dependencies are installed in a non-standard prefix at `/opt/extra/openssl` and `/opt/extra/zlib` respectively, rather than the typical system locations like `/usr/lib`.

The CMake configuration fails with errors about missing OpenSSL and zlib headers and libraries. The CMakeLists.txt file does not have the proper configuration to search for these libraries in non-standard locations.

## Environment Details

- **Operating System**: Ubuntu 22.04
- **CMake Version**: 3.22.1
- **Compiler**: g++ 11.4.0
- **OpenSSL Location**: `/opt/extra/openssl` (version 3.0.2)
  - Headers: `/opt/extra/openssl/include`
  - Libraries: `/opt/extra/openssl/lib64`
- **zlib Location**: `/opt/extra/zlib` (version 1.2.11)
  - Headers: `/opt/extra/zlib/include`
  - Libraries: `/opt/extra/zlib/lib`
- **Project Location**: `/app/ssl_project`
- **Build Types**: Both Debug and Release configurations must work
- **Tests**: The project includes CTest test cases that must pass

## Success Criteria

The task is considered complete when:

1. CMake configuration completes successfully for both Debug and Release builds
2. The project compiles without errors in both Debug and Release modes
3. The compiled binaries link correctly against OpenSSL and zlib in `/opt/extra`
4. All CTest test cases pass when executed with `ctest`
5. Running `ldd` on the compiled binary shows it links against `/opt/extra/openssl` and `/opt/extra/zlib` libraries (not system libraries)
6. The application runs successfully and produces expected output showing OpenSSL and zlib version information
7. Both environment variables and/or CMakeLists.txt modifications are properly configured to locate the non-standard library paths

## Constraints

- You must NOT modify the source code files (main.cpp, crypto_utils.cpp, crypto_utils.h, test_crypto.cpp)
- You must NOT copy or move the libraries from `/opt/extra` to system locations
- The solution must work for both Debug and Release build types
- All tests must pass using the standard `ctest` command

## Hints (Optional)

- CMake provides `CMAKE_PREFIX_PATH` to specify additional search locations
- Environment variables like `CMAKE_PREFIX_PATH`, `OPENSSL_ROOT_DIR`, and `ZLIB_ROOT` can help CMake find libraries
- The `find_package()` command in CMake can be configured with HINTS or PATHS
- Consider using `pkg-config` paths if the libraries provide `.pc` files
- Runtime linking may require setting `LD_LIBRARY_PATH` or using `RPATH` in CMake
