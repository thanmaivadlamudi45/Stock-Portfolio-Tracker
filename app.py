from h2o_wave import main, app, Q, ui

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330,
    "AMZN": 170,
}


def init_client(q: Q):
    q.client.report = []
    q.client.total_value = 0
    q.client.status = ''


@app('/')
async def serve(q: Q):
    if q.args.init:
        init_client(q)

    if not hasattr(q.client, 'report'):
        init_client(q)

    if q.args.add_stock:
        stock = q.args.stock
        qty = q.args.qty

        try:
            qty = int(qty)
            if qty <= 0:
                raise ValueError
        except Exception:
            q.client.status = 'Enter a valid quantity greater than 0.'
        else:
            if stock in stock_prices:
                price = stock_prices[stock]
                value = price * qty
                q.client.report.append(
                    {
                        'stock': stock,
                        'quantity': qty,
                        'price': price,
                        'value': value,
                    }
                )
                q.client.total_value += value
                q.client.status = f'Added {stock} x {qty}.'
            else:
                q.client.status = 'Stock not found in the price list.'

    if q.args.save_report:
        with open('stock_report.txt', 'w') as file:
            file.write('===== STOCK INVESTMENT REPORT =====\n\n')
            for item in q.client.report:
                file.write(
                    f"{item['stock']} | Quantity: {item['quantity']} | Price: ${item['price']} | Value: ${item['value']}\n"
                )
            file.write(f"\nTotal Investment Value = ${q.client.total_value}\n")
        q.client.status = "Report saved successfully as 'stock_report.txt'."

    q.page['meta'] = ui.meta_card(
        box='1 1 4 1',
        title='Stock Portfolio Tracker',
        subtitle='Interactive Wave app for stock investment tracking.',
    )

    q.page['intro'] = ui.markdown_card(
        box='1 2 4 2',
        title='How it works',
        content='''
- Select a stock ticker and quantity.
- Add stocks to your portfolio.
- Save the portfolio summary to `stock_report.txt`.
''',
    )

    q.page['form'] = ui.form_card(
        box='1 4 2 6',
        title='Add Stock',
        items=[
            ui.dropdown(
                name='stock',
                label='Stock ticker',
                choices=[ui.choice(name=s, label=f'{s} (${p})') for s, p in stock_prices.items()],
                value='AAPL',
            ),
            ui.textbox(name='qty', label='Quantity', value='1', type='number'),
            ui.buttons(
                items=[
                    ui.button(name='add_stock', label='Add stock', primary=True),
                    ui.button(name='save_report', label='Save report', secondary=True),
                ]
            ),
        ],
    )

    q.page['summary'] = ui.table_card(
        box='3 4 2 6',
        title='Investment summary',
        columns=[
            ui.table_column(name='stock', label='Stock'),
            ui.table_column(name='quantity', label='Quantity'),
            ui.table_column(name='price', label='Price', format='$0'),
            ui.table_column(name='value', label='Value', format='$0'),
        ],
        rows=[
            ui.table_row(name=str(i), values=[item['stock'], str(item['quantity']), f'${item['price']}', f'${item['value']}'])
            for i, item in enumerate(q.client.report)
        ],
        caption=f'Total investment: ${q.client.total_value}',
    )

    q.page['pricing'] = ui.table_card(
        box='1 10 4 6',
        title='Available stock prices',
        columns=[
            ui.table_column(name='ticker', label='Ticker'),
            ui.table_column(name='price', label='Price', format='$0'),
        ],
        rows=[
            ui.table_row(name=s, values=[s, f'${p}']) for s, p in stock_prices.items()
        ],
    )

    if q.client.status:
        q.page['status'] = ui.message_bar_card(
            box='1 16 4 2',
            title='Status',
            type='info',
            text=q.client.status,
        )

    await q.page.save()


# To run this Wave app:
#   python3 -m h2o_wave run app.py
