import asyncio
import os
import asyncpg
from dotenv import load_dotenv

load_dotenv()

async def run():
    conn = await asyncpg.connect(
        user=os.getenv('POSTGRES_USER', 'postgres'),
        password=os.getenv('POSTGRES_PASSWORD', 'changeme'),
        host=os.getenv('POSTGRES_HOST', 'localhost'),
        port=int(os.getenv('POSTGRES_PORT', 5432)),
        database=os.getenv('POSTGRES_DB', 'o2c_agent'),
    )
    row = await conn.fetchrow(
        "SELECT definition FROM pg_views WHERE viewname='product_stock_summary'"
    )
    if row:
        print('View exists:', row['definition'][:300])
    else:
        print('View not found - using products table directly')

    cols = await conn.fetch(
        "SELECT column_name FROM information_schema.columns WHERE table_name='products' ORDER BY column_name"
    )
    print('Products columns:', [r['column_name'] for r in cols])
    await conn.close()

asyncio.run(run())
