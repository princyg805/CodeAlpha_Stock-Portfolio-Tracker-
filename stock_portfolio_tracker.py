import csv
from datetime import datetime


# Hardcoded prices (change/add as needed)
PRICE_DICT = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "MSFT": 420.0,
    "GOOGL": 150.0,
    "AMZN": 190.0,
}


def normalize_symbol(symbol: str) -> str:
    return symbol.strip().upper()


def parse_quantity(qty_str: str) -> int:
    qty_str = qty_str.strip()
    if not qty_str:
        raise ValueError("Quantity cannot be empty")
    qty = int(qty_str)
    if qty <= 0:
        raise ValueError("Quantity must be a positive integer")
    return qty


def main() -> None:
    print("=== Stock Portfolio Tracker ===")
    print("Available symbols (based on PRICE_DICT):")
    print(", ".join(sorted(PRICE_DICT.keys())))
    print()

    holdings = []  # list of dicts: {symbol, quantity, price, value}

    while True:
        raw_symbol = input("Enter stock symbol (or 'done' to finish): ").strip()
        if raw_symbol.lower() == "done":
            break

        symbol = normalize_symbol(raw_symbol)
        if not symbol:
            print("Please enter a valid symbol.\n")
            continue

        if symbol not in PRICE_DICT:
            print(f"Unknown symbol '{symbol}'. Using PRICE_DICT only.\n")
            continue

        raw_qty = input(f"Enter quantity for {symbol}: ").strip()
        try:
            quantity = parse_quantity(raw_qty)
        except ValueError as e:
            print(f"Invalid quantity: {e}.\n")
            continue

        price = float(PRICE_DICT[symbol])
        value = price * quantity
        holdings.append({"symbol": symbol, "quantity": quantity, "price": price, "value": value})
        print(f"Added: {quantity} x {symbol} @ {price:.2f} = {value:.2f}\n")

    if not holdings:
        print("No holdings entered. Exiting.")
        return

    total_investment = sum(h["value"] for h in holdings)

    print("\n=== Portfolio Summary ===")
    for h in holdings:
        print(
            f'{h["quantity"]} x {h["symbol"]} @ {h["price"]:.2f} = {h["value"]:.2f}'
        )

    print(f"\nTotal investment value: {total_investment:.2f}")

    # Optional save
    save_choice = input("\nSave results? Type 'txt', 'csv', or press Enter to skip: ").strip().lower()
    if not save_choice:
        print("No file saved.")
        return

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if save_choice == "txt":
        filename = f"portfolio_{timestamp}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write("Stock Portfolio Tracker\n")
            f.write(f"Saved at: {datetime.now().isoformat()}\n\n")
            f.write("Holdings:\n")
            for h in holdings:
                f.write(
                    f'{h["quantity"]} x {h["symbol"]} @ {h["price"]:.2f} = {h["value"]:.2f}\n'
                )
            f.write(f"\nTotal investment value: {total_investment:.2f}\n")

        print(f"Saved to {filename}")

    elif save_choice == "csv":
        filename = f"portfolio_{timestamp}.csv"
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["symbol", "quantity", "price", "value"])
            writer.writeheader()
            for h in holdings:
                writer.writerow(h)
            # Append a totals row for convenience
            writer.writerow({"symbol": "TOTAL", "quantity": "", "price": "", "value": f"{total_investment:.2f}"})

        print(f"Saved to {filename}")

    else:
        print("Invalid choice. No file saved.")


if __name__ == "__main__":
    main()

