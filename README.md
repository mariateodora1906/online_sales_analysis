# Online Sales Analysis

A Python project that models the products and the shopping cart of an online store for baby products. It is the final project of the course *Introduction to Git and GitHub*.

## Features

- add, find, display, update and remove products
- calculate the total value of the inventory
- add products to the cart, with a stock check
- display the cart and calculate the total to pay

## Classes

| Class | File | Role |
|---|---|---|
| `Product` | `product.py` | Stores the name, price and quantity of a product and validates the data |
| `ProductManager` | `product_manager.py` | Manages the list of available products |
| `Cart` | `cart.py` | Manages the products chosen by the customer and the total to pay |

`main.py` is the main program: it adds the products, removes one, updates a quantity and adds 3 random products to the cart.

## How to run

```
python main.py
```

Only Python 3 is needed, with no extra packages. The content of the cart is different at each run.

## Branches

- `main` - the final version
- `add-product-removal` - removing products by name
- `add-cart-functionality` - the customer's cart

## Data security

`config.json` contains confidential data, so it is listed in `.gitignore` and is not published on GitHub. The `screenshots/` folder is ignored too.
