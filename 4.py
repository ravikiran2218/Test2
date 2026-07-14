celsius = [20, 30, 40, 50]
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))
result = list(filter(lambda f: f > 100, fahrenheit))
print("Fahrenheit:", fahrenheit)
print("Above 100°F:", result)