import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd

    return (pd,)


@app.cell
def _(pd):
    customers = pd.read_csv('./data/raw/olist_customers_dataset.csv')
    orders = pd.read_csv('./data/raw/olist_order_items_dataset.csv')
    items = pd.read_csv('./data/raw/olist_order_items_dataset.csv')
    return (orders,)


@app.cell
def _(orders):
    orders


if __name__ == "__main__":
    app.run()
