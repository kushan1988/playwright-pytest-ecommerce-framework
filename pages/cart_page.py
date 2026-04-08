class CartPage:

    def __init__(self, page):
        self.page = page
        self.cart_items = ".cart_item"
        self.remove_btn = "#remove-sauce-labs-backpack"
        self.checkout_btn = "#checkout"

    def get_cart_items_count(self):
        return self.page.locator(self.cart_items).count()

    def remove_item(self):
        self.page.click(self.remove_btn)
    
    def click_checkout(self):
        self.page.click(self.checkout_btn)