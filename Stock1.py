import tkinter as tk
from tkinter import messagebox, filedialog
import csv

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 135,
    "AMZN": 120,
    "MSFT": 310
}

class StockTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📈 Stock Portfolio Tracker")
        self.portfolio = {}
        self.total = 0

        # --- GUI Elements ---
        self.create_widgets()

    def create_widgets(self):
        # Stock input section
        tk.Label(self.root, text="Stock Symbol:").grid(row=0, column=0, padx=5, pady=5)
        self.symbol_entry = tk.Entry(self.root)
        self.symbol_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.root, text="Quantity:").grid(row=1, column=0, padx=5, pady=5)
        self.qty_entry = tk.Entry(self.root)
        self.qty_entry.grid(row=1, column=1, padx=5, pady=5)

        self.add_button = tk.Button(self.root, text="Add to Portfolio", command=self.add_stock)
        self.add_button.grid(row=2, column=0, columnspan=2, pady=10)

        # Portfolio display
        self.output_text = tk.Text(self.root, height=10, width=50)
        self.output_text.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        self.total_label = tk.Label(self.root, text="Total Investment: $0")
        self.total_label.grid(row=4, column=0, columnspan=2)

        # Save button
        self.save_button = tk.Button(self.root, text="Save to CSV", command=self.save_to_csv)
        self.save_button.grid(row=5, column=0, columnspan=2, pady=10)

    def add_stock(self):
        symbol = self.symbol_entry.get().upper()
        qty_str = self.qty_entry.get()

        if symbol not in stock_prices:
            messagebox.showerror("Error", f"Stock '{symbol}' not in price list.")
            return

        try:
            qty = int(qty_str)
        except ValueError:
            messagebox.showerror("Error", "Quantity must be a number.")
            return

        self.portfolio[symbol] = self.portfolio.get(symbol, 0) + qty
        self.update_display()

        # Clear inputs
        self.symbol_entry.delete(0, tk.END)
        self.qty_entry.delete(0, tk.END)

    def update_display(self):
        self.output_text.delete(1.0, tk.END)
        self.total = 0
        self.output_text.insert(tk.END, f"{'Stock':<10}{'Qty':<10}{'Value ($)':<10}\n")
        self.output_text.insert(tk.END, "-" * 30 + "\n")

        for stock, qty in self.portfolio.items():
            value = stock_prices[stock] * qty
            self.total += value
            self.output_text.insert(tk.END, f"{stock:<10}{qty:<10}{value:<10}\n")

        self.total_label.config(text=f"Total Investment: ${self.total}")

    def save_to_csv(self):
        if not self.portfolio:
            messagebox.showinfo("Nothing to Save", "No stock data to save.")
            return

        file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                 filetypes=[("CSV files", "*.csv")],
                                                 title="Save Portfolio")

        if file_path:
            with open(file_path, mode="w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Stock", "Quantity", "Value"])
                for stock, qty in self.portfolio.items():
                    writer.writerow([stock, qty, stock_prices[stock] * qty])
                writer.writerow(["Total Investment", "", self.total])
            messagebox.showinfo("Saved", f"Portfolio saved to {file_path}")

# --- Run the App ---
if __name__ == "__main__":
    root = tk.Tk()
    app = StockTrackerApp(root)
    root.mainloop()
