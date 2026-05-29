import sqlite3
import pandas as pd
from datetime import datetime

print("🚀 Inicializando o Pipeline de Dados Operacionais...")

# Conecta ao banco de dados (se o arquivo não existir, ele cria na hora)
conn = sqlite3.connect('bookstore_operations.db')
cursor = conn.cursor()

# Criando as tabelas do zero (Limpando as antigas se houver)
cursor.executescript('''
    DROP TABLE IF EXISTS products;
    DROP TABLE IF EXISTS inventory;
    DROP TABLE IF EXISTS invoices;
    DROP TABLE IF EXISTS vendor_reports;

    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        title TEXT,
        vendor_type TEXT
    );

    CREATE TABLE inventory (
        product_id INTEGER PRIMARY KEY,
        physical_qty INTEGER,
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );

    CREATE TABLE invoices (
        invoice_id TEXT PRIMARY KEY,
        product_id INTEGER,
        received_qty INTEGER,
        received_date TEXT,
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );

    CREATE TABLE vendor_reports (
        product_id INTEGER PRIMARY KEY,
        reported_qty INTEGER,
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );
''')
print("📊 Estrutura das tabelas SQL criada com sucesso.")

# Dados de simulação
products_data = [
    (101, 'Python para Analise de Dados', 'Distributor'),
    (102, 'Mastering SQL', 'Distributor'),
    (103, 'A Arte da Logistica', 'Distributor'),
    (201, 'Poemas de Outono (Indie)', 'Independent'),
    (202, 'Cronicas Urbanas (Indie)', 'Independent')
]

inventory_data = [
    (101, 15), 
    (102, 5),  
    (103, 20), # Esse estoque está parado há muito tempo
    (201, 8),  # Fisicamente temos 8 unidades...
    (202, 12)
]

invoices_data = [
    ('NF-9982', 101, 30, '2025-12-15'), 
    ('NF-9412', 102, 10, '2026-01-10'), 
    ('NF-8122', 103, 25, '2025-08-10')  # NOTA ANTIGA! Mais de 180 dias de pendência
]

vendor_reports_data = [
    (201, 10), # O fornecedor acha que temos 10! Discrepância de -2 unidades.
    (202, 12)  
]

# Inserindo os dados nas tabelas
cursor.executemany("INSERT INTO products VALUES (?, ?, ?);", products_data)
cursor.executemany("INSERT INTO inventory VALUES (?, ?);", inventory_data)
cursor.executemany("INSERT INTO invoices VALUES (?, ?, ?, ?);", invoices_data)
cursor.executemany("INSERT INTO vendor_reports VALUES (?, ?);", vendor_reports_data)
conn.commit()

print("💾 Dados operacionais simulados inseridos no banco.")

# QUERY 1: Auditoria de divergências com Editoras Independentes
query_discrepancies = '''
    SELECT 
        p.product_id AS [Product ID],
        p.title AS [Book Title],
        vr.reported_qty AS [Vendor Reported Qty],
        i.physical_qty AS [Internal Physical Qty],
        (i.physical_qty - vr.reported_qty) AS [Discrepancy]
    FROM products p
    JOIN vendor_reports vr ON p.product_id = vr.product_id
    JOIN inventory i ON p.product_id = i.product_id
    WHERE (i.physical_qty - vr.reported_qty) != 0;
'''

# QUERY 2: Alerta de notas fiscais de distribuidores com mais de 6 meses (180 dias)
query_invoice_aging = '''
    SELECT 
        inv.invoice_id AS [Invoice ID],
        p.title AS [Book Title],
        inv.received_qty AS [Original Invoice Qty],
        i.physical_qty AS [Current Physical Stock],
        inv.received_date AS [Received Date],
        CAST((JulianDay('2026-05-29') - JulianDay(inv.received_date)) AS INTEGER) AS [Days Outstanding]
    FROM invoices inv
    JOIN products p ON inv.product_id = p.product_id
    JOIN inventory i ON inv.product_id = i.product_id
    WHERE [Days Outstanding] > 180;
'''

print("🔄 Executando analise de dados corporativos...")

# Executa as queries usando o Pandas
df_discrepancies = pd.read_sql_query(query_discrepancies, conn)
df_aging = pd.read_sql_query(query_invoice_aging, conn)

# Exporta os resultados para um Excel profissional com abas separadas
with pd.ExcelWriter('Operational_Reconciliation_Report.xlsx', engine='openpyxl') as writer:
    df_discrepancies.to_excel(writer, sheet_name='Independent Mismatches', index=False)
    df_aging.to_excel(writer, sheet_name='Expired Distributor Invoices', index=False)

# Fecha a conexão de forma segura
conn.close()

print("✨ Sucesso! O relatório 'Operational_Reconciliation_Report.xlsx' foi gerado.")
print("📁 O pipeline foi executado de ponta a ponta.")