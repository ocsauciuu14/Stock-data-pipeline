import sqlalchemy
from vnstock import Vnstock 
import pandas as pd


password = "Stock123456"
connection_url = f"mssql+pyodbc://sa:{password}@127.0.0.1:1433/master?driver=ODBC+Driver+17+for+SQL+Server&TrustServerCertificate=yes"
engine = sqlalchemy.create_engine(connection_url, isolation_level="AUTOCOMMIT")
try:
    db_name = "Stock_DE"
    with engine.connect() as conn:
        conn.execute(sqlalchemy.text(f"IF NOT EXISTS (SELECT name FROM sys.databases WHERE name = '{db_name}') CREATE DATABASE {db_name}"))
        print(f"--- Đã thông suốt với SQL Server ---")
    # Kết nối vào DB Stock_DE để đổ dữ liệu
    engine_stock = sqlalchemy.create_engine(f"mssql+pyodbc://sa:{password}@127.0.0.1:1433/{db_name}?driver=ODBC+Driver+17+for+SQL+Server&TrustServerCertificate=yes")
    # Lấy dữ liệu các cổ phiếu
    tickers = ['HPG', 'VCI' , 'MSN' , 'ACB']
    
    for symbol in tickers :
        try:
            print(f"--- Đang lấy dữ liệu cho {symbol} ---")  
            #tạo đối tượng
            stock = Vnstock().stock(symbol=symbol, source = 'VCI')
            #lấy dữ liệu
            df = stock.quote.history(start='2023-01-01', end='2026-03-31')
            if not df.empty:
                table_name = f"{symbol.lower()}_data"
                df.to_sql(table_name, con=engine_stock, if_exists='replace', index=False)
                print(f"--- Đã nạp {len(df)} dòng dữ liệu {symbol} vào SQL Server ---")
            else : 
                print(f"--- Không có dữ liệu cho {symbol} ---")
        except Exception as e:
            print(f"Lỗi khi lấy dữ liệu cho {symbol}: {e}")        

    # Đẩy vào SQL Server
    

except Exception as e:
    print(f"Lỗi rồi: {e}")