# 1. All possible True / False combinations for two conditions (A and B)
combinations = [
    (False, False),
    (False, True),
    (True, False),
    (True, True)
]

# 2. Test De Morgan's First Law:  not (A and B)  ==  (not A) or (not B)
print("=== Law 1: not (A and B) == (not A) or (not B) ===")
for A, B in combinations:
    left_side = not (A and B)
    right_side = (not A) or (not B)
    print(f"A={str(A):5} | B={str(B):5} -> Left: {str(left_side):5} | Right: {str(right_side):5} | Equal? {left_side == right_side}")

print()

# 3. Test De Morgan's Second Law: not (A or B)   ==  (not A) and (not B)
print("=== Law 2: not (A or B) == (not A) and (not B) ===")
for A, B in combinations:
    left_side = not (A or B)
    right_side = (not A) and (not B)
    print(f"A={str(A):5} | B={str(B):5} -> Left: {str(left_side):5} | Right: {str(right_side):5} | Equal? {left_side == right_side}")
