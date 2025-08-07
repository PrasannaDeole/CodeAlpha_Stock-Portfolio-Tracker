import tkinter as tk
from tkinter import messagebox, filedialog
import csv
import yfinance as yf

class StockTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📈 Live Stock Portfolio Tracker")
        self.portfolio = {}  # {symbol: (quantity, latest_price)}
        self.total = 0
        self.create_widgets()

    def create_widgets(self):
        # Input Fields
        tk.Label(self.root, text="Stock Symbol:").grid(row=0, column=0, padx=5, pady=5)
        self.symbol_entry = tk.Entry(self.root)
        self.symbol_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.root, text="Quantity:").grid(row=1, column=0, padx=5, pady=5)
        self.qty_entry = tk.Entry(self.root)
        self.qty_entry.grid(row=1, column=1, padx=5, pady=5)

        self.add_button = tk.Button(self.root, text="Add to Portfolio", command=self.add_stock)
        self.add_button.grid(row=2, column=0, columnspan=2, pady=10)

        # Display Area
        self.output_text = tk.Text(self.root, height=12, width=60)
        self.output_text.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        self.total_label = tk.Label(self.root, text="Total Investment: $0")
        self.total_label.grid(row=4, column=0, columnspan=2)

        self.save_button = tk.Button(self.root, text="Save to CSV", command=self.save_to_csv)
        self.save_button.grid(row=5, column=0, columnspan=2, pady=10)

    def get_live_price(self, symbol):
        try:
            stock = yf.Ticker(symbol)
            price = stock.info.get("regularMarketPrice")
            return price
        except Exception as e:
            print(f"Error fetching price for {symbol}: {e}")
            return None

    def add_stock(self):
        symbol = self.symbol_entry.get().upper()
        qty_str = self.qty_entry.get()

        try:
            qty = int(qty_str)
        except ValueError:
            messagebox.showerror("Invalid Input", "Quantity must be a number.")
            return

        price = self.get_live_price(symbol)
        if price is None:
            messagebox.showerror("Invalid Symbol", f"Could not retrieve price for '{symbol}'.")
            return

        self.portfolio[symbol] = (self.portfolio.get(symbol, (0, price))[0] + qty, price)
        self.update_display()

        # Clear input fields
        self.symbol_entry.delete(0, tk.END)
        self.qty_entry.delete(0, tk.END)

    def update_display(self):
        self.output_text.delete(1.0, tk.END)
        self.total = 0
        self.output_text.insert(tk.END, f"{'Stock':<10}{'Qty':<10}{'Price':<10}{'Value ($)':<10}\n")
        self.output_text.insert(tk.END, "-" * 50 + "\n")

        for symbol, (qty, price) in self.portfolio.items():
            value = qty * price
            self.total += value
            self.output_text.insert(tk.END, f"{symbol:<10}{qty:<10}{price:<10.2f}{value:<10.2f}\n")

        self.total_label.config(text=f"Total Investment: ${self.total:.2f}")

    def save_to_csv(self):
        if not self.portfolio:
            messagebox.showinfo("Nothing to Save", "No stocks in portfolio.")
            return

        file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                 filetypes=[("CSV files", "*.csv")],
                                                 title="Save Portfolio")
        if file_path:
            with open(file_path, mode="w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Stock", "Quantity", "Price", "Value"])
                for symbol, (qty, price) in self.portfolio.items():
                    writer.writerow([symbol, qty, price, qty * price])
                writer.writerow(["Total Investment", "", "", self.total])
            messagebox.showinfo("Saved", f"Portfolio saved to {file_path}")

# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = StockTrackerApp(root)
    root.mainloop()
