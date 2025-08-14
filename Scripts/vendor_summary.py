import pandas as pd
import sqlite3
import logging
from ingestion_db import ingest_db


logging.basicConfig(
    filename = "logs/get_vendor_summary.log",
    level = logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    filemode = "a"
)

def create_vendor_summary(conn):
    '''this function merge different tables to get overall vendor summary'''
    final_table = pd.read_sql_query(""" with freight_summary as 
        (select
        VendorNumber,sum(Freight) as FreightCost
        from vendor_invoice 
        group by VendorNumber
        order by FreightCost desc),
        purchases_summary as 
            (select
            p.VendorNumber,p.VendorName, p.Brand,p.Description,p.PurchasePrice, pp.Volume, pp.Price as Actualprice,
            sum(p.Quantity) as TotalPurchaseQuantity,
            sum(p.Dollars) as TotalPurchaseDollars
            from purchases p join purchase_prices pp on p.Brand = pp.Brand
            where p.Purchaseprice >0
            group by p.VendorNumber,p.VendorName,p.Brand,p.Description,p.PurchasePrice, pp.Volume,Actualprice
            order by TotalPurchaseDollars),
        sales_summary as 
            (select VendorNo, Brand, 
            sum(SalesDollars) as TotalSalesDollars,
            sum(SalesPrice) as TotalSalesPrice,
            sum(SalesQuantity) as TotalSalesQuantity,
            sum(ExciseTax) as TotalExcisetax
            from Sales
            group by VendorNo, Brand
            order by TotalSalesDollars)

        select
            ps.VendorNumber,ps.VendorName, ps.Brand,ps.Description,ps.PurchasePrice, ps.Volume, 
            ps.Actualprice,ps.TotalPurchaseQuantity, ps.TotalPurchaseDollars,
            ss.TotalSalesQuantity, ss.TotalSalesDollars, ss.TotalSalesPrice, ss.TotalExcisetax, fs.FreightCost
            from purchases_summary as ps
            left join sales_summary as ss on  ps.VendorNumber= ss.VendorNo and ps.Brand = ss.Brand
            left join freight_summary as fs on ps.VendorNumber= fs.VendorNumber
            order by ps.TotalPurchaseDollars desc""", conn)
    return final_table

def clean_data(df):
    '''This function will clean the data'''
    #removing space from categorical variable
    df["VendorName"] = df["VendorName"].str.strip()
    #fill missing value with 0
    df.fillna(0, inplace = True)
    # create some new column
    df['GrossProfit'] = df['TotalSalesDollars'] - df['TotalPurchaseDollars']
    df['ProfitMargin'] = (df['GrossProfit']/df['TotalSalesDollars'])*100
    df['StockTurnover'] = df['TotalSalesQuantity'] / df['TotalPurchaseQuantity']
    df['salestopurchaseratio'] = df['TotalSalesDollars']/ df['TotalPurchaseDollars']
    return df

if __name__ == "__main__":
    #creating database connection
    conn = sqlite3.connect("INVENTORY.DB")
    logging.info("creating vendor_sales_summary table..........")
    summary_df = create_vendor_summary(conn)
    logging.info(summary_df.head())
    logging.info("cleaning data....")
    clean_df = clean_data(summary_df)
    logging.info(clean_df.head())
    logging.info("ingesting data")
    ingest_db(clean_df,"vendor_sales_summary",conn)
    logging.info("ingestion complete")




