#ifndef CRYPTO_UTILS_H
#define CRYPTO_UTILS_H

#include <string>

namespace crypto {

/**
 * Get OpenSSL version string
 */
std::string get_openssl_version();

/**
 * Get zlib version string
 */
std::string get_zlib_version();

/**
 * Compute SHA256 hash of input string
 * @param input The string to hash
 * @return Hex-encoded SHA256 hash
 */
std::string sha256_hash(const std::string& input);

/**
 * Compress a string using zlib
 * @param input The string to compress
 * @return Compressed data as string
 */
std::string compress_string(const std::string& input);

/**
 * Decompress a zlib-compressed string
 * @param compressed The compressed data
 * @return Decompressed string
 */
std::string decompress_string(const std::string& compressed);

} // namespace crypto

#endif // CRYPTO_UTILS_H
