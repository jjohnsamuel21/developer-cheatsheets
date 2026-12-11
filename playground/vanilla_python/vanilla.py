# Basic try/except/else/finally
try:
    result = 10 / 0
except ZeroDivisionError:                # catch specific type
    print("Division by zero!")
except (TypeError, ValueError) as e:     # catch multiple types
    print(f"Type or value error: {e}")
except Exception as e:                   # catch any non-system exception
    print(f"Unexpected: {e}")
    raise                                # re-raise the same exception
else:
    print("No exception occurred")      # runs only if no exception
finally:
    print("Always runs")  