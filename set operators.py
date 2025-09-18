def union(a, b):
    """Return the union of sets a and b."""
    return a | b

def intersection(a, b):
    """Return the intersection of sets a and b."""
    return a & b

def difference(a, b):
    """Return the difference of sets a and b (a - b)."""
    return a - b

def symmetric_difference(a, b):
    """Return the symmetric difference of sets a and b."""
    return a ^ b

def power_set(s):
    """Return the power set of set s as a set of sets (not frozensets)."""
    from itertools import chain, combinations
    return [set(subset) for r in range(len(s)+1) for subset in combinations(s, r)]

def format_set(s):
    """Format a set for display, using ∅ for the empty set."""
    if not s:
        return '∅'
    return '{' + ', '.join(str(x) for x in sorted(s)) + '}'

# Interactive mode for set operations (excluding power set)
def parse_set_input(prompt):
    s = input(prompt)
    return set(int(x.strip()) for x in s.split(',') if x.strip())

def main():
    print("How many sets do you want to define? (e.g. 3):")
    try:
        n = int(input("Number of sets: "))
    except ValueError:
        print("Invalid number.")
        return

    sets = {}
    # Use letters for set names: A, B, C, ...
    import string
    letters = string.ascii_uppercase
    for i in range(n):
        name = letters[i]
        print(f"Enter set {name} (comma-separated, e.g. 1,2,3):")
        sets[name] = parse_set_input(f"{name} = ")

    print("Defined sets:")
    for name, s in sets.items():
        print(f"{name}: {s}")

    print("Enter an equation using your sets (use | for union, & for intersection, - for difference, ^ for symmetric difference):")
    print("Example: (A | B) - (A & B)")
    print("Power set example: power_set(A)")
    print("Type 'exit' to quit.")
    allowed_names = sets.copy()
    allowed_names['power_set'] = power_set
    while True:
        eq = input("Equation: ")
        if eq.strip().lower() == 'exit':
            break
        try:
            result = eval(eq, {"__builtins__": None}, allowed_names)
            # Format power set output
            if isinstance(result, list) and all(isinstance(x, set) for x in result):
                print("Result: { " + ', '.join(format_set(x) for x in result) + " }")
            elif isinstance(result, set):
                print("Result:", format_set(result))
            else:
                print("Result:", result)
        except Exception as e:
            print("Invalid equation:", e)

# Example usage:
if __name__ == "__main__":
    A = {1, 2, 3}
    B = {2, 3, 4}
    print("A:", format_set(A))
    print("B:", format_set(B))
    print("Union:", format_set(union(A, B)))
    print("Intersection:", format_set(intersection(A, B)))
    print("Difference (A - B):", format_set(difference(A, B)))
    print("Symmetric Difference:", format_set(symmetric_difference(A, B)))
    print("Power Set of A:", "{ " + ', '.join(format_set(x) for x in power_set(A)) + " }")
    main()
