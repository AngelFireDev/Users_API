import pyodbc

try:
    conexion = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=LAPTOP-VSF5OKOU\\SQLDEVELOPER;"
        "DATABASE=IntelligentDevicesDB;"
        "Trusted_Connection=yes;"
        "Encrypt=no;"
    )
    print("✅ Conexión exitosa a SQL Server")
except Exception as e:
    print("❌ Error al conectar:")
    print(e)
