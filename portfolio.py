import csv
import os

stock_prices = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 410.0,
    "INFY": 18.0,
}
def save_portfolio(holdings, total_value):
    choice = input("Save report as .txt or .csv? (txt/csv/no): ").strip().lower()

    if choice == "no" or choice == "":
        print("File save skipped.")
        return

    filename = input("Enter output file name (e.g. portfolio): ").strip()
    if not filename:
        filename = "portfolio"

    try:
        if choice == "csv":
            path = filename if filename.lower().endswith(".csv") else filename + ".csv"
            with open(path, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Stock", "Quantity", "Price", "Subtotal"])
                for row in holdings:
                    writer.writerow([row["symbol"], row["qty"], row["price"], row["subtotal"]])
                writer.writerow(["TOTAL", "", "", f"{total_value:.2f}"])
            print(f"Saved to {os.path.abspath(path)}")

        elif choice == "txt":
            path = filename if filename.lower().endswith(".txt") else filename + ".txt"
            with open(path, "w", encoding="utf-8") as f:
                f.write("Stock Portfolio Summary\n")
                f.write("-" * 35 + "\n")
                for row in holdings:
                    f.write(
                        f"{row['symbol']}: {row['qty']} x ${row['price']:.2f} = ${row['subtotal']:.2f}\n"
                    )
                f.write("-" * 35 + "\n")
                f.write(f"Total Investment: ${total_value:.2f}\n")
            print(f"Saved to {os.path.abspath(path)}")

        else:
            print("Invalid format. Choose txt, csv, or no.")
    except OSError as e:
        print(f"Error saving file: {e}")


def main():
    print("=== Stock Portfolio Tracker ===")
    print("Available stocks:", ", ".join(f"{k} (${v:.2f})" for k, v in stock_prices.items()))
    print("Type 'done' as stock name to finish.\n")

    holdings = []
    total_value = 0.0

    while True:
        symbol = input("Enter stock symbol: ").strip().upper()
        if symbol == "DONE":
            break

        if symbol not in stock_prices:
            print("Stock not found in price list. Try again.")
            continue

        try:
            qty = float(input(f"Enter quantity for {symbol}: ").strip())
            if qty <= 0:
                print("Quantity must be greater than 0.")
                continue
        except ValueError:
            print("Please enter a valid number for quantity.")
            continue

        price = stock_prices[symbol]
        subtotal = price * qty
        total_value += subtotal

        holdings.append({
            "symbol": symbol,
            "qty": qty,
            "price": price,
            "subtotal": subtotal,
        })
        print(f"Added {qty} x {symbol} = ${subtotal:.2f}\n")

    if not holdings:
        print("No stocks added.")
        return

    print("\n--- Portfolio Summary ---")
    for row in holdings:
        print(
            f"{row['symbol']:<6} | Qty: {row['qty']:<6} | "
            f"Price: ${row['price']:<7.2f} | Subtotal: ${row['subtotal']:.2f}"
        )
    print(f"Total Investment Value: ${total_value:.2f}\n")

    save_portfolio(holdings, total_value)


if __name__ == "__main__":
    main()
