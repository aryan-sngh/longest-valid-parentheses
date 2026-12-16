def get_longest_valid_len(s):
    best = 0
    # Store indices; -1 acts as a baseline before the string starts
    idx_stack = [-1]

    for idx, bracket in enumerate(s):
        if bracket == "(":
            idx_stack.append(idx)
        else:
            idx_stack.pop()
            # Empty stack means current ')' has no matching '('
            if len(idx_stack) == 0:
                idx_stack.append(idx)
            else:
                curr_len = idx - idx_stack[-1]
                if curr_len > best:
                    best = curr_len

    return best


# Quick checks with sample inputs
sample_tests = ["(()", ")()())", ""]
for test in sample_tests:
    print(f"{test!r} -> {get_longest_valid_len(test)}")
