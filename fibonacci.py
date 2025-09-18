import time

N = 10000  
fibonacci = [0, 1]

start = time.time()

for i in range(2, N):
    fibonacci.append(fibonacci[-1] + fibonacci[-2])

end = time.time()

print(f"Generados {N} números de Fibonacci en {end - start:.6f} segundos.")
print("Serie:", fibonacci)




##Recursivo
import time

def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)

N = 10  
fib_series = []

start = time.time()
for i in range(N):
    fib_series.append(fibonacci(i))
end = time.time()

print(f"Generados {N} números de Fibonacci en {end - start:.6f} segundos.")
print("Serie:", fib_series)
