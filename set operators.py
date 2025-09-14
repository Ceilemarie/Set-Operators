# Simple set operations in Python
#
# Operator definitions:
#   |  : Union (A | B) - all elements in A or B or both
#   &  : Intersection (A & B) - elements common to both A and B
#   -  : Difference (A - B) - elements in A but not in B
#   ^  : Symmetric Difference (A ^ B) - elements in A or B but not both
#   power_set(A): All possible subsets of A (not used in equations)
#
# Example: (A | B) - (A & B) gives elements in A or B but not both (same as A ^ B)
#
# Enter sets as comma-separated values, e.g. 1,2,3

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
    """Return the power set of set s as a set of frozensets."""
    from itertools import chain, combinations
    return set(frozenset(subset) for r in range(len(s)+1) for subset in combinations(s, r))

# Interactive mode for set operations (excluding power set)
def parse_set_input(prompt):
    s = input(prompt)
    return set(int(x.strip()) for x in s.split(',') if x.strip())

def main():
    print("Enter set A (comma-separated, e.g. 1,2,3):")
    A = parse_set_input("A = ")

    print("Enter set B (comma-separated, e.g. 2,3,4):")
    B = parse_set_input("B = ")
    
    print("Enter an equation using A and B (use | for union, & for intersection, - for difference, ^ for symmetric difference):")
    print("Example: (A | B) - (A & B)")
    print("Type 'exit' to quit.")
    allowed_names = {'A': A, 'B': B}
    while True:
        eq = input("Equation: ")
        if eq.strip().lower() == 'exit':
            break
        try:
            result = eval(eq, {"__builtins__": None}, allowed_names)
            print("Result:", result)
        except Exception as e:
            print("Invalid equation:", e)

# Example usage:
if __name__ == "__main__":
    A = {1, 2, 3}
    B = {2, 3, 4}
    print("A:", A)
    print("B:", B)
    print("Union:", union(A, B))
    print("Intersection:", intersection(A, B))
    print("Difference (A - B):", difference(A, B))
    print("Symmetric Difference:", symmetric_difference(A, B))
    print("Power Set of A:", power_set(A))
    main()
