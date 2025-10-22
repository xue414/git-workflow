def dedupe(items):
    """Remove duplicates from a list while preserving order"""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def add(a, b):
    """Simple addition"""
    return a + b


if __name__ == "__main__":
    print("Dedupe result:", dedupe([1, 2, 2, 3, 1]))
    print("Addition result:", add(2, 3))
