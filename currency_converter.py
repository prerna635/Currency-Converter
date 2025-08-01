import requests

def get_exchange_rate(from_currency, to_currency):
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    url = f"https://api.frankfurter.app/latest?from={from_currency}&to={to_currency}"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        print(" API Response:", data)

        if response.status_code == 200 and "rates" in data and to_currency in data["rates"]:
            return data["rates"][to_currency]
        else:
            print(" Error: Invalid response or currency code.")
            return None
    except Exception as e:
        print(f"Exception occurred: {e}")
        return None

def convert_currency():
    print("------ Welcome to Currency Converter -----")
    from_currency = input("Enter base currency (e.g., USD): ").strip()
    to_currency = input("Enter target currency (e.g., INR): ").strip()

    try:
        amount = float(input(f"Enter amount in {from_currency.upper()}: "))
    except ValueError:
        print(" Invalid amount. Please enter a numeric value.")
        return

    rate = get_exchange_rate(from_currency, to_currency)

    if rate:
        converted_amount = amount * rate
        print(f"\n{amount} {from_currency.upper()} = {converted_amount:.2f} {to_currency.upper()} (Rate: 1 {from_currency.upper()} = {rate:.4f} {to_currency.upper()})")
    else:
        print(" Failed to fetch exchange rate. Please check the currency codes or try again later.")

if __name__ == "__main__":
    convert_currency()


