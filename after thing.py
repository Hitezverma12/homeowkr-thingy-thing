def primeNumbers(num):
    prime = [True for i in range(num + 1)]
    unique_crossings = 0
    total_slashes = 0

    p = 2
    while p * p <= num:
        if prime[p]:
            for i in range(p * p, num + 1, p):
                total_slashes += 1
                if prime[i]:
                    prime[i] = False
                    unique_crossings += 1
        p += 1

    codes = [p for p in range(10, num + 1) if prime[p]]
    for code in codes:
        print(code)

    print("Total two-digit codes:", len(codes))
    print("Unique numbers crossed out:", unique_crossings)
    print("Total crossings (from p*p):", total_slashes)


num = 99
print("Following are the two-digit prime codes up to", num)
primeNumbers(num)
