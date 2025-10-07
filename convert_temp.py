def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return celsius * 9/5 + 32

def main():
    print("=== Patient Temperature Converter (C -> F) ===")
    c = float(input("Enter patient's temperature in Celsius (C): "))
    f = celsius_to_fahrenheit(c)
    print(f"\nResult: {c:.1f} C = {f:.1f} F")
    
    if c >= 38:
        print("Note: This is considered a fever (≥ 38°C).")
    elif c >= 37.5:
        print("Note: Low-grade fever (37.5–38°C).")
    else:
        print("Note: Temperature in typical/normal range.")

if __name__ == "__main__":
    main()
