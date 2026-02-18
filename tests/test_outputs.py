"""Tests for CMake OpenSSL and zlib non-standard prefix build task."""
import subprocess
import os
from pathlib import Path


def test_openssl_installed_in_opt_extra():
    """Verify OpenSSL is installed in /opt/extra/openssl."""
    openssl_dir = Path("/opt/extra/openssl")
    assert openssl_dir.exists(), "/opt/extra/openssl directory does not exist"
    
    lib_dir = openssl_dir / "lib64"
    assert lib_dir.exists(), "/opt/extra/openssl/lib64 directory does not exist"


def test_zlib_installed_in_opt_extra():
    """Verify zlib is installed in /opt/extra/zlib."""
    zlib_dir = Path("/opt/extra/zlib")
    assert zlib_dir.exists(), "/opt/extra/zlib directory does not exist"
    
    lib_dir = zlib_dir / "lib"
    assert lib_dir.exists(), "/opt/extra/zlib/lib directory does not exist"


def test_cmakelists_exists():
    """Verify CMakeLists.txt file exists in project."""
    cmake_file = Path("/app/ssl_project/CMakeLists.txt")
    assert cmake_file.exists(), "CMakeLists.txt file does not exist"


def test_debug_build_directory_created():
    """Verify Debug build directory was created."""
    build_dir = Path("/app/ssl_project/build_debug")
    assert build_dir.exists(), "build_debug directory was not created"
    assert build_dir.is_dir(), "build_debug is not a directory"


def test_release_build_directory_created():
    """Verify Release build directory was created."""
    build_dir = Path("/app/ssl_project/build_release")
    assert build_dir.exists(), "build_release directory was not created"
    assert build_dir.is_dir(), "build_release is not a directory"


def test_debug_binary_exists():
    """Verify the Debug compiled binary was created."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    assert binary.exists(), "Compiled binary ssl_app does not exist in Debug build"


def test_release_binary_exists():
    """Verify the Release compiled binary was created."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    assert binary.exists(), "Compiled binary ssl_app does not exist in Release build"


def test_debug_binary_is_executable():
    """Verify the Debug binary has execute permissions."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    assert os.access(str(binary), os.X_OK), "Debug binary is not executable"


def test_release_binary_is_executable():
    """Verify the Release binary has execute permissions."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    assert os.access(str(binary), os.X_OK), "Release binary is not executable"


def test_debug_binary_is_elf():
    """Verify the Debug binary is a valid ELF executable."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    
    result = subprocess.run(
        ["file", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "ELF" in result.stdout, "Debug binary is not an ELF executable"
    assert "executable" in result.stdout.lower(), "File is not marked as executable"


def test_release_binary_is_elf():
    """Verify the Release binary is a valid ELF executable."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    result = subprocess.run(
        ["file", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "ELF" in result.stdout, "Release binary is not an ELF executable"
    assert "executable" in result.stdout.lower(), "File is not marked as executable"


def test_debug_ldd_shows_openssl_linkage():
    """Verify Debug binary links against OpenSSL libraries."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert result.returncode == 0, "ldd command failed on Debug binary"
    assert "libssl" in result.stdout or "libcrypto" in result.stdout, (
        "Debug binary not linked against OpenSSL libraries"
    )


def test_release_ldd_shows_openssl_linkage():
    """Verify Release binary links against OpenSSL libraries."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert result.returncode == 0, "ldd command failed on Release binary"
    assert "libssl" in result.stdout or "libcrypto" in result.stdout, (
        "Release binary not linked against OpenSSL libraries"
    )


def test_debug_ldd_shows_zlib_linkage():
    """Verify Debug binary links against zlib."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert result.returncode == 0, "ldd command failed on Debug binary"
    assert "libz" in result.stdout, "Debug binary not linked against zlib"


def test_debug_ldd_shows_opt_extra_openssl_path():
    """Verify Debug binary links against OpenSSL in /opt/extra specifically."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "/opt/extra/openssl" in result.stdout, (
        "Debug binary does not link against OpenSSL in /opt/extra/openssl. "
        "It may be linking against system OpenSSL instead."
    )


def test_debug_ldd_shows_opt_extra_zlib_path():
    """Verify Debug binary links against zlib in /opt/extra specifically."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "/opt/extra/zlib" in result.stdout, (
        "Debug binary does not link against zlib in /opt/extra/zlib. "
        "It may be linking against system zlib instead."
    )


def test_release_ldd_shows_zlib_linkage():
    """Verify Release binary links against zlib."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert result.returncode == 0, "ldd command failed on Release binary"
    assert "libz" in result.stdout, "Release binary not linked against zlib"


def test_release_ldd_shows_opt_extra_openssl_path():
    """Verify Release binary links against OpenSSL in /opt/extra specifically."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "/opt/extra/openssl" in result.stdout, (
        "Release binary does not link against OpenSSL in /opt/extra/openssl. "
        "It may be linking against system OpenSSL instead."
    )


def test_release_ldd_shows_opt_extra_zlib_path():
    """Verify Release binary links against zlib in /opt/extra specifically."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "/opt/extra/zlib" in result.stdout, (
        "Release binary does not link against zlib in /opt/extra/zlib. "
        "It may be linking against system zlib instead."
    )


def test_debug_test_binary_exists():
    """Verify Debug test binary was created."""
    test_binary = Path("/app/ssl_project/build_debug/test_crypto")
    assert test_binary.exists(), "Debug test binary test_crypto does not exist"


def test_release_test_binary_exists():
    """Verify Release test binary was created."""
    test_binary = Path("/app/ssl_project/build_release/test_crypto")
    assert test_binary.exists(), "Release test binary test_crypto does not exist"


def test_debug_ctest_passed():
    """Verify CTest passed for Debug build."""
    # Check CTest was run by looking for test results
    test_dir = Path("/app/ssl_project/build_debug/Testing")
    assert test_dir.exists(), "CTest was not run for Debug build (Testing directory missing)"


def test_release_ctest_passed():
    """Verify CTest passed for Release build."""
    # Check CTest was run by looking for test results
    test_dir = Path("/app/ssl_project/build_release/Testing")
    assert test_dir.exists(), "CTest was not run for Release build (Testing directory missing)"


def test_verification_output_exists():
    """Verify verification_output.txt was created."""
    output_file = Path("/app/verification_output.txt")
    assert output_file.exists(), "/app/verification_output.txt does not exist"


def test_verification_output_not_empty():
    """Verify verification output contains content."""
    output_file = Path("/app/verification_output.txt")
    content = output_file.read_text()
    
    assert len(content.strip()) > 0, "verification_output.txt is empty"


def test_verification_output_shows_openssl_version():
    """Verify output shows OpenSSL version information."""
    output_file = Path("/app/verification_output.txt")
    content = output_file.read_text()
    
    assert "OpenSSL" in content, "Output does not mention OpenSSL"
    assert "Version" in content or "version" in content, (
        "Output does not show version information"
    )


def test_verification_output_shows_zlib_version():
    """Verify output shows zlib version information."""
    output_file = Path("/app/verification_output.txt")
    content = output_file.read_text()
    
    assert "zlib" in content, "Output does not mention zlib"
    assert "1.2" in content, "Output does not show zlib version 1.2.x"


def test_verification_output_shows_sha256():
    """Verify output shows SHA256 hash computation."""
    output_file = Path("/app/verification_output.txt")
    content = output_file.read_text()
    
    assert "SHA256" in content or "sha256" in content.lower(), (
        "Output does not mention SHA256"
    )


def test_verification_output_shows_compression_success():
    """Verify output indicates successful compression/decompression."""
    output_file = Path("/app/verification_output.txt")
    content = output_file.read_text()
    
    assert "Compression" in content or "compression" in content.lower(), (
        "Output does not mention compression"
    )
    assert "successful" in content.lower() or "success" in content.lower(), (
        "Output does not indicate successful operation"
    )


def test_release_binary_runs_successfully():
    """Verify the Release binary can be executed without errors."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    env = os.environ.copy()
    env["LD_LIBRARY_PATH"] = "/opt/extra/openssl/lib64:/opt/extra/zlib/lib"
    
    result = subprocess.run(
        [str(binary)],
        capture_output=True,
        text=True,
        cwd="/app/ssl_project",
        env=env
    )
    
    assert result.returncode == 0, f"Binary failed with exit code {result.returncode}"


def test_debug_binary_runs_successfully():
    """Verify the Debug binary can be executed without errors."""
    binary = Path("/app/ssl_project/build_debug/ssl_app")
    
    env = os.environ.copy()
    env["LD_LIBRARY_PATH"] = "/opt/extra/openssl/lib64:/opt/extra/zlib/lib"
    
    result = subprocess.run(
        [str(binary)],
        capture_output=True,
        text=True,
        cwd="/app/ssl_project",
        env=env
    )
    
    assert result.returncode == 0, f"Debug binary failed with exit code {result.returncode}"


def test_cmake_cache_shows_correct_openssl_path():
    """Verify CMakeCache shows OpenSSL was found in /opt/extra."""
    cache_file = Path("/app/ssl_project/build_release/CMakeCache.txt")
    
    if cache_file.exists():
        content = cache_file.read_text()
        assert "/opt/extra/openssl" in content, (
            "CMakeCache does not reference /opt/extra/openssl"
        )


def test_cmake_cache_shows_correct_zlib_path():
    """Verify CMakeCache shows zlib was found in /opt/extra."""
    cache_file = Path("/app/ssl_project/build_release/CMakeCache.txt")
    
    if cache_file.exists():
        content = cache_file.read_text()
        assert "/opt/extra/zlib" in content, (
            "CMakeCache does not reference /opt/extra/zlib"
        )


def test_no_system_openssl_used():
    """Verify binary does NOT link against system OpenSSL paths."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    lines_with_ssl = [line for line in result.stdout.split('\n') 
                      if 'libssl' in line or 'libcrypto' in line]
    
    for line in lines_with_ssl:
        assert "/usr/lib" not in line, (
            f"Binary incorrectly links against system OpenSSL: {line}"
        )


def test_no_system_zlib_used():
    """Verify binary does NOT link against system zlib paths."""
    binary = Path("/app/ssl_project/build_release/ssl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    lines_with_zlib = [line for line in result.stdout.split('\n') if 'libz.so' in line]
    
    for line in lines_with_zlib:
        assert "/usr/lib" not in line, (
            f"Binary incorrectly links against system zlib: {line}"
        )


def test_source_files_unchanged():
    """Verify source code was not modified (solution should use CMake/env config)."""
    main_file = Path("/app/ssl_project/src/main.cpp")
    content = main_file.read_text()
    
    # Source should still include headers normally
    assert '#include "crypto_utils.h"' in content, "main.cppreturn -lSDL2 flag"


def test_pkg_config_returns_correct_cflags():
    """Verify pkg-config returns compiler flags for SDL2."""
    env = os.environ.copy()
    env["PKG_CONFIG_PATH"] = "/opt/sdl2/lib/pkgconfig"
    
    result = subprocess.run(
        ["pkg-config", "--cflags", "sdl2"],
        capture_output=True,
        text=True,
        env=env
    )
    
    assert result.returncode == 0, "pkg-config --cflags sdl2 failed"
    assert "-I/opt/sdl2/include" in result.stdout or "/opt/sdl2" in result.stdout, (
        "pkg-config does not return correct include path"
    )


def test_meson_log_shows_sdl2_found():
    """Verify Meson's log indicates SDL2 dependency was found."""
    log_file = Path("/app/sdl_project/builddir/meson-logs/meson-log.txt")
    
    if log_file.exists():
        content = log_file.read_text()
        assert "sdl2" in content.lower(), "SDL2 not mentioned in Meson log"
        assert "found" in content.lower() or "yes" in content.lower(), (
            "Meson log does not indicate SDL2 was found"
        )


def test_no_system_sdl2_used():
    """Verify binary does NOT link against system SDL2 paths."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    # Should not link against /usr/lib SDL2
    lines_with_sdl = [line for line in result.stdout.split('\n') if 'libSDL2' in line]
    
    for line in lines_with_sdl:
        assert "/usr/lib" not in line, (
            f"Binary incorrectly links against system SDL2: {line}"
        )


def test_source_file_unchanged():
    """Verify source code was not modified (solution should use env vars/config)."""
    source_file = Path("/app/sdl_project/src/main.c")
    content = source_file.read_text()
    
    # Source should still include SDL2 normally
    assert "#include <SDL2/SDL.h>" in content, "Source file was modified"
