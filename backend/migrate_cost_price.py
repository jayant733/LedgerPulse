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
    exists = await conn.fetchval(
        "SELECT COUNT(*) FROM information_schema.columns "
        "WHERE table_name='products' AND column_name='cost_price_inr'"
    )
    if exists:
        print('Column cost_price_inr already exists')
    else:
        await conn.execute('ALTER TABLE products ADD COLUMN cost_price_inr NUMERIC(12,2)')
        print('Added cost_price_inr column to products table')
    await conn.close()

asyncio.run(run())
