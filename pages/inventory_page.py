class InventoryPage:

    def __init__(self, page):
        self.page = page
        self.add_to_cart_btn = "#add-to-cart-sauce-labs-backpack"
        self.cart_icon = ".shopping_cart_link"
        self.cart_badge = ".shopping_cart_badge"

    def add_item_to_cart(self):
        self.page.click(self.add_to_cart_btn)

    def go_to_cart(self):
        self.page.click(self.cart_icon)

    def get_cart_count(self):
        return self.page.locator(self.cart_badge).inner_text()