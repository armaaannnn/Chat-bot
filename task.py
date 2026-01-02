import pandas as pd
import sqlite3


spreadsheet_0 = pd.read_excel("spreadsheet_0.xlsx")
spreadsheet_1 = pd.read_excel("spreadsheet_1.xlsx")
spreadsheet_2 = pd.read_excel("spreadsheet_2.xlsx")


conn = sqlite3.connect("shipping_data.db")
cursor = conn.cursor()


for _, row in spreadsheet_0.iterrows():
    cursor.execute("""
        INSERT INTO shipments (shipping_id, product_name, quantity, origin, destination)
        VALUES (?, ?, ?, ?, ?)
    """, (row['shipping_id'], row['product_name'], row['quantity'], row['origin'], row['destination']))


merged_data = pd.merge(spreadsheet_1, spreadsheet_2, on='shipping_id', how='left')


expanded_data = pd.DataFrame()
for _, row in merged_data.iterrows():
    for _ in range(row['quantity']):
        expanded_data = expanded_data.append(row, ignore_index=True)


for _, row in expanded_data.iterrows():
    cursor.execute("""
        INSERT INTO shipments (shipping_id, product_name, quantity, origin, destination)
        VALUES (?, ?, ?, ?, ?)
    """, (row['shipping_id'], row['product_name'], 1, row['origin'], row['destination']))


conn.commit()
conn.close()
