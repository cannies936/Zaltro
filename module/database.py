import asyncio
import libsql
import os

conn = None 
db_lock = asyncio.Lock()

async def connect():
    global conn
    async with db_lock:
        if conn is not None:
            conn = await asyncio.to_thread(libsql.connect, database=os.getenv("DATABASE_URL"), auth_token=os.getenv("TURSO_AUTH_TOKEN"))
            await asyncio.to_thread(conn.execute, """CREATE TABLE IF NOT EXISTS verify_panels(message_id TEXT PRIMARY KEY, role_id TEXT NOT NULL)""")
            await asyncio.to_thread(conn.execute, """CREATE TABLE IF NOT EXISTS honeypots(channel_id TEXT NOT NULL)""")
            await asyncio.to_thread(conn.commit)
            return conn


async def close():
    global conn
    async with db_lock:
        if conn is not None:
            await asyncio.to_thread(conn.close)

async def add_panel(message_id: int, role_id: int): 
    conn = await connect()
    async with db_lock:
        await asyncio.to_thread(conn.execute, """INSERT INTO verify_panels(message_id, role_id) VALUES(?, ?)""", (str(message_id), str(role_id)))
        await asyncio.to_thread(conn.commit)

async def get_panel(message_id: int):
    conn = await connect()
    async with db_lock:
        result = await asyncio.to_thread(conn.execute, """SELECT role_id FROM verify_panels WHERE message_id = ?""", (message_id,))
        row = await asyncio.to_thread(result.fetchone)
        return int(row[0]) if row else None

async def delete_panels(message_id: int):
    conn = await connect()
    async with db_lock:
        await asyncio.to_thread(conn.execute, """DELETE FROM verify_panels WHERE message_id = ?""", (message_id,))
        await asyncio.to_thread(conn.commit)
  
async def add_honeypots(channel_id: int):
    conn = await connect()
    async with db_lock:
        await asyncio.to_thread(conn.execute, """INSERT INTO honeypots(channel_id) VALUES(?)""", (channel_id,))
        await asyncio.to_thread(conn.commit)
    
async def get_honeypots():
    conn = await connect()
    async with db_lock:
        result = await asyncio.to_thread(conn.execute, """SELECT channel_id FROM honeypots""",)
        rows = await asyncio.to_thread(result.fetchall)
        return [int(row[0]) for row in rows]

async def delete_honeypots(channel_id: int):
    conn = await connect()
    async with db_lock:
        await asyncio.to_thread(conn.execute, """DELETE FROM honeypots WHERE channel_id = ?""", (str(channel_id),))
        await asyncio.to_thread(conn.commit)
