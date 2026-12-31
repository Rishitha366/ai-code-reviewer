"""Run the reviewer on small test cases and save its answers for scoring.

Usage: python evaluate.py
"""
from review import MODEL, review

# (name, has_bug, code). Only the code is sent to the model.
CASES = [
    ("Off by one", True, """def total(nums):
    result = 0
    for i in range(1, len(nums)):
        result += nums[i]
    return result
"""),
    ("Wrong comparison", True, """def is_adult(age):
    '''True if the person is 18 or older.'''
    return age > 18

print("18 is adult:", is_adult(18))
"""),
    ("File never closed", True, """def read_name(path):
    f = open(path)
    return f.readline().strip()
"""),
    ("Changing a list while looping", True, """def remove_evens(nums):
    for n in nums:
        if n % 2 == 0:
            nums.remove(n)
    return nums
"""),
    ("Infinite loop", True, """def countdown(n):
    while n > 0:
        print(n)
"""),
    ("Unsafe eval", True, """def calculate():
    text = input("Enter a sum: ")
    return eval(text)
"""),
    ("Hardcoded password", True, """def login(password):
    return password == "admin123"
"""),
    ("Missing return", True, """def square(x):
    answer = x * x

print(square(4) + 1)
"""),
    ("Correct: largest number", False, """def largest(nums):
    if not nums:
        return None
    return max(nums)
"""),
    ("Correct: greeting", False, """def greet(name):
    return f"Hello, {name}!"
"""),
]

if __name__ == "__main__":
    with open("results_run.md", "w", encoding="utf-8") as out:
        out.write(f"# Results ({MODEL})\n")
        for number, (name, has_bug, code) in enumerate(CASES, 1):
            print(f"Testing {number}/{len(CASES)}: {name}")
            expected = "has a bug" if has_bug else "no bug"
            out.write(f"\n## {number}. {name} (expected: {expected})\n\n")
            out.write(review(code, run=True) + "\n")
            out.flush()
    print("Done! Open results_run.md")
