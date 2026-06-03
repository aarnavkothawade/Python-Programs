def fibonacci(n):
    if n <= 0:
        print("Please enter a positive number of terms.")
        return []
    
    sequence = []
    
    if n >= 1:
        sequence.append(0)
    if n >= 2:
        sequence.append(1)
    
    for i in range(2, n):
        next_term = sequence[i-1] + sequence[i-2]
        sequence.append(next_term)
    
    print(f"Fibonacci Sequence ({n} terms):")
    print("  " + " , ".join(map(str, sequence)))
    return sequence

n = int(input("Enter the number of Fibonacci terms to generate: "))
fibonacci(n)  