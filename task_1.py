def caching_fibonacci():
    
    cache = {}

    def fibonacci(n):
        """
        Рекурсивна функція для обчислення n-го числа Фібоначчі
        з використанням кешу.
        """
        # Базові випадки
        if n <= 0:
            return 0
        elif n == 1:
            return 1

        # Перевірка, чи є значення в кеші
        if n in cache:
            return cache[n]

        # Рекурсивне обчислення збереження в кеш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci

fib = caching_fibonacci()

print(fib(10))  
print(fib(15)) 
