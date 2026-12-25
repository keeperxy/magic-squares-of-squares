#pragma once

#include <charconv>
#include <cstdio>
#include <string_view>

// A partial conversion would silently run a different scan.
template <typename UInt>
bool parse_scan_number(const char* option, std::string_view text, UInt& value) {
    if (text.starts_with('+')) {
        text.remove_prefix(1);
    }
    const char* end = text.data() + text.size();
    const auto result = std::from_chars(text.data(), end, value);
    if (result.ec != std::errc{} || result.ptr != end) {
        std::fprintf(stderr, "%s expects an unsigned decimal integer in range\n",
                     option);
        return false;
    }
    return true;
}
