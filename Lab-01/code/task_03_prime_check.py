n = int(input('Enter a number: '))

is_prime = n > 1

for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break

print(n, 'is prime' if is_prime else 'is not prime')
