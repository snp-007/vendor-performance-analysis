import sqlite3
import pandas as pd
from sqlalchemy import create_engine

from ingestion_db import ingest_db
from logger_config import get_logger

logger = get_logger(
    "get_vendor_summary",
    "get_vendor_summary.log"
)


def create_vendor_summary(conn):
    """
    Merge purchases, sales, and vendor invoice data
    to create an overall vendor summary.
    """

    vendor_sales_summary = pd.read_sql_query(
        """
        WITH FreightSummary AS (
            SELECT
                VendorNumber,
                SUM(Freight) AS FreightCost
            FROM vendor_invoice
            GROUP BY VendorNumber
        ),

        PurchaseSummary AS (
            SELECT
                p.VendorNumber,
                p.VendorName,
                p.Brand,
                p.Description,
                p.PurchasePrice,
                pp.Price AS ActualPrice,
                pp.Volume,
                SUM(p.Quantity) AS TotalPurchaseQuantity,
                SUM(p.Dollars) AS TotalPurchaseDollars
            FROM purchases p
            JOIN purchase_prices pp
                ON p.Brand = pp.Brand
            WHERE p.PurchasePrice > 0
            GROUP BY
                p.VendorNumber,
                p.VendorName,
                p.Brand,
                p.Description,
                p.PurchasePrice,
                pp.Price,
                pp.Volume
        ),

        SalesSummary AS (
            SELECT
                VendorNo,
                Brand,
                SUM(SalesQuantity) AS TotalSalesQuantity,
                SUM(SalesDollars) AS TotalSalesDollars,
                SUM(SalesPrice) AS TotalSalesPrice,
                SUM(ExciseTax) AS TotalExciseTax
            FROM sales
            GROUP BY VendorNo, Brand
        )

        SELECT
            ps.VendorNumber,
            ps.VendorName,
            ps.Brand,
            ps.Description,
            ps.PurchasePrice,
            ps.ActualPrice,
            ps.Volume,
            ps.TotalPurchaseQuantity,
            ps.TotalPurchaseDollars,
            ss.TotalSalesQuantity,
            ss.TotalSalesDollars,
            ss.TotalSalesPrice,
            ss.TotalExciseTax,
            fs.FreightCost

        FROM PurchaseSummary ps

        LEFT JOIN SalesSummary ss
            ON ps.VendorNumber = ss.VendorNo
            AND ps.Brand = ss.Brand

        LEFT JOIN FreightSummary fs
            ON ps.VendorNumber = fs.VendorNumber

        ORDER BY ps.TotalPurchaseDollars DESC
        """,
        conn,
    )

    return vendor_sales_summary




def clean_data(df):
    """
    Clean data and create analytical metrics.
    """

    logger.info("Starting data cleaning")

    # Data type conversion
    df["Volume"] = pd.to_numeric(df["Volume"], errors="coerce")

    # Handle missing values
    df.fillna(0, inplace=True)

    # Remove whitespace
    df["VendorName"] = df["VendorName"].astype(str).str.strip()
    df["Description"] = df["Description"].astype(str).str.strip()

    # Business Metrics
    df["GrossProfit"] = (
        df["TotalSalesDollars"]
        - df["TotalPurchaseDollars"]
    )

    df["ProfitMargin"] = (
        df["GrossProfit"]
        / df["TotalSalesDollars"]
    ) * 100

    df["StockTurnover"] = (
        df["TotalSalesQuantity"]
        / df["TotalPurchaseQuantity"]
    )

    df["SalesToPurchaseRatio"] = (
        df["TotalSalesDollars"]
        / df["TotalPurchaseDollars"]
    )

    logger.info("Data cleaning completed")

    return df


def main():

    logger.info("Creating database connection")

    conn = sqlite3.connect("inventory.db")

    logger.info("Generating vendor summary table")

    summary_df = create_vendor_summary(conn)

    logger.info(
        f"Vendor summary created successfully. Shape: {summary_df.shape}"
    )

    logger.info("Cleaning vendor summary data")

    logger.info("Columns before cleaning:")
    logger.info(summary_df.columns.tolist())

    clean_df = clean_data(summary_df)

    print(clean_df.columns.tolist())

    logger.info(
        f"Data cleaning completed. Shape: {clean_df.shape}"
    )

    logger.info("Creating SQLAlchemy engine")

    engine = create_engine("sqlite:///inventory.db")

    logger.info("Ingesting vendor_sales_summary table")

    ingest_db(
        clean_df,
        "vendor_sales_summary",
        engine
    )

    logger.info("vendor_sales_summary table created successfully")

    conn.close()

    logger.info("Process completed successfully")


if __name__ == "__main__":
    main()