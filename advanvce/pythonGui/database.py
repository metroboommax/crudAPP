import sqlite3 as sql
con = sql.connect("inventory.db")
cur = con.cursor()
cur.execute('''create table if not exists users(
            id integer primary key autoincrement,
            fullname varchar not null,
            password varchar not null,
            address varchar not null,
            email varchar not null,
            contact varchar not null,
            remark varchar not null
)''')