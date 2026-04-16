import aiosqlite

DB_PATH = "bookings.db"


async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                username TEXT,
                full_name TEXT NOT NULL,
                phone TEXT NOT NULL,
                service TEXT NOT NULL,
                desired_date TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()


async def save_booking(user_id: int, username: str, full_name: str,
                       phone: str, service: str, desired_date: str) -> int:
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            """INSERT INTO bookings (user_id, username, full_name, phone, service, desired_date)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (user_id, username, full_name, phone, service, desired_date)
        )
        await db.commit()
        return cursor.lastrowid


async def get_all_bookings() -> list[dict]:
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM bookings ORDER BY created_at DESC"
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]
