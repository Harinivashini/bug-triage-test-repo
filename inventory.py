# inventory.py

class InventoryManager:
    """
    A simple class to manage product stock levels.
    """
    def __init__(self, stock_levels):
        """
        Initializes the manager with a dictionary of product stock.
        Example: {'apples': 10, 'bananas': 5, 'oranges': 0}
        """
        self.stock = stock_levels

    def is_in_stock(self, product_name):
        """
        Checks if a product is in stock.
        There is a bug here: it should check if the stock is GREATER THAN 0,
        but it incorrectly checks if the product key exists in the dictionary.
        This means it will report a product with 0 stock as being "in stock".
        """
        # BUG: This returns True even if stock is 0.
        # It should be: `return self.stock.get(product_name, 0) > 0`
        return product_name in self.stock

    def get_stock_count(self, product_name):
        """Returns the stock count for a given product."""
        return self.stock.get(product_name, 0)


# --- Example Usage (to understand the bug) ---
# stock_data = {'apples': 10, 'bananas': 5, 'oranges': 0}
# manager = InventoryManager(stock_data)

# Check for oranges
# print(f"Are oranges in stock? {manager.is_in_stock('oranges')}")
# Expected Output: False
# Actual Output: True