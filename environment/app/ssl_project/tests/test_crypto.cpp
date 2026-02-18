#include "crypto_utils.h"
#include <iostream>
#include <cassert>

void test_openssl_version() {
    std::string version = crypto::get_openssl_version();
    assert(!version.empty());
    assert(version.find("OpenSSL") != std::string::npos);
    std::cout << "✓ OpenSSL version test passed" << std::endl;
}

void test_zlib_version() {
    std::string version = crypto::get_zlib_version();
    assert(!version.empty());
    assert(version.find("1.2") != std::string::npos);
    std::cout << "✓ zlib version test passed" << std::endl;
}

void test_sha256_known_hash() {
    // Known SHA256 hash for "Hello, World!"
    std::string input = "Hello, World!";
    std::string expected = "dffd6021bb2bd5b0af676290809ec3a53191dd81c7f70a4b28688a362182986f";
    std::string result = crypto::sha256_hash(input);
    assert(result == expected);
    std::cout << "✓ SHA256 known hash test passed" << std::endl;
}

void test_sha256_empty_string() {
    std::string input = "";
    std::string expected = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
    std::string result = crypto::sha256_hash(input);
    assert(result == expected);
    std::cout << "✓ SHA256 empty string test passed" << std::endl;
}

void test_compression_round_trip() {
    std::string original = "This is a test string for compression";
    std::string compressed = crypto::compress_string(original);
    std::string decompressed = crypto::decompress_string(compressed);
    assert(original == decompressed);
    assert(compressed.size() < original.size());
    std::cout << "✓ Compression round trip test passed" << std::endl;
}

void test_compression_large_string() {
    // Create a large repetitive string
    std::string original;
    for (int i = 0; i < 1000; i++) {
        original += "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
    }
    
    std::string compressed = crypto::compress_string(original);
    std::string decompressed = crypto::decompress_string(compressed);
    
    assert(original == decompressed);
    // Repetitive data should compress well
    assert(compressed.size() < original.size() / 10);
    std::cout << "✓ Large string compression test passed" << std::endl;
}

void test_compression_random_data() {
    std::string original = "a1b2c3d4e5f6g7h8i9j0k!@#$%^&*()";
    std::string compressed = crypto::compress_string(original);
    std::string decompressed = crypto::decompress_string(compressed);
    assert(original == decompressed);
    std::cout << "✓ Random data compression test passed" << std::endl;
}

int main() {
    std::cout << "Running crypto utility tests..." << std::endl;
    std::cout << "================================" << std::endl;
    
    try {
        test_openssl_version();
        test_zlib_version();
        test_sha256_known_hash();
        test_sha256_empty_string();
        test_compression_round_trip();
        test_compression_large_string();
        test_compression_random_data();
        
        std::cout << "================================" << std::endl;
        std::cout << "All tests passed!" << std::endl;
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "Test failed with exception: " << e.what() << std::endl;
        return 1;
    }
}
