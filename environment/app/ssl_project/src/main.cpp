#include "crypto_utils.h"
#include <iostream>

int main() {
    std::cout << "SSL/Crypto Application" << std::endl;
    std::cout << "======================" << std::endl;
    
    // Display library versions
    std::cout << "OpenSSL Version: " << crypto::get_openssl_version() << std::endl;
    std::cout << "zlib Version: " << crypto::get_zlib_version() << std::endl;
    std::cout << std::endl;
    
    // Test SHA256 hashing
    std::string test_input = "Hello, World!";
    std::string hash = crypto::sha256_hash(test_input);
    std::cout << "SHA256('" << test_input << "'): " << hash << std::endl;
    std::cout << std::endl;
    
    // Test compression/decompression
    std::string original = "This is a test string that will be compressed and then decompressed.";
    std::cout << "Original: " << original << std::endl;
    std::cout << "Original size: " << original.size() << " bytes" << std::endl;
    
    std::string compressed = crypto::compress_string(original);
    std::cout << "Compressed size: " << compressed.size() << " bytes" << std::endl;
    
    std::string decompressed = crypto::decompress_string(compressed);
    std::cout << "Decompressed: " << decompressed << std::endl;
    
    if (original == decompressed) {
        std::cout << "Compression/decompression successful!" << std::endl;
    } else {
        std::cout << "ERROR: Decompressed data doesn't match original" << std::endl;
        return 1;
    }
    
    return 0;
}
