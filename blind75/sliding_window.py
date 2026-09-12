def longest_unique_substring_length(s: str) -> int:
    # This dictionary remembers the last index at which we saw each character.
    # Example: after processing "abc", char_map = {'a': 0, 'b': 1, 'c': 2}
    char_map = {}

    # 'left' is the start of our current "window" of unique characters.
    # The window is the substring s[left:right+1].
    left = 0

    # 'max_len' keeps track of the biggest window size we've seen so far.
    max_len = 0

    # 'right' walks through the string one character at a time.
    # This is the "expand" side of the sliding window.
    for right, char in enumerate(s):

        # Have we seen this character before, AND is that previous
        # occurrence still inside our current window (>= left)?
        # If yes, it's a duplicate we need to get rid of.
        if char in char_map and char_map[char] >= left:
            # Shrink the window by moving 'left' to just past
            # the previous occurrence of this character.
            left = char_map[char] + 1

        # Record/update the most recent index where this character was seen.
        char_map[char] = right

        # Current window size is (right - left + 1).
        # Update max_len if this window is the biggest so far.
        current_window_size = right - left + 1
        max_len = max(max_len, current_window_size)

    return max_len


print(longest_unique_substring_length("asemjain"))  # Expected output: 3 ("sem" or "aem")
