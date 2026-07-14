def calculate_tax(*salaries):
    try:
        tax = list(map(lambda x: x * 10 / 100, salaries))
        print("Tax List:", tax)
        print("Total Tax:", sum(tax))

    except TypeError:
        print("Enter only numbers")

    except Exception:
        print("Some error occurred")

calculate_tax(10000, 20000, 30000)