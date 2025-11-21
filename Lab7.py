def nice_substring(s: str):
    if len(s) < 2:
        return ""

    chars = set(s)
    
    for i in range(len(s)):
        c = s[i]
        if c.swapcase() not in chars:
            left = nice_substring(s[:i])
            right = nice_substring(s[i+1:])
            return left if len(left) >= len(right) else right
    return s

if __name__ == '__main__':
    s = input("")
    result = nice_substring(s)
    print(result)