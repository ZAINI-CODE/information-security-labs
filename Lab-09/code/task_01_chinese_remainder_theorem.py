# LAB 9: Implement Chinese Remainder Theorem (CRT)
# Using Naive Approach

# Given values
nums = [3, 5, 7]
rems = [2, 3, 2]

# Initialize x = 1
x = 1

print("Chinese Remainder Theorem (CRT)")
print("--------------------------------")

# Check congruences until all conditions are satisfied
while True:
    flag = True

    for j in range(len(nums)):
        if x % nums[j] != rems[j]:
            flag = False
            break

    if flag:
        print("Smallest positive integer x =", x)
        break

    x += 1

# Verify the final answer
print("\nVerification:")
for j in range(len(nums)):
    print(f"{x} % {nums[j]} = {x % nums[j]}")
