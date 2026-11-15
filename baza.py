import sqlite3
conn = sqlite3.connect("baza.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
create table if not exists tablica(
id integer primary key autoincrement, name text, date datetime, number text
)
""")
conn.commit()

cur.execute("insert into tablica(name, date, number) values(?,?,?)", ['Mihail', '07.09.1980', '+234'])
conn.commit()

for i in range(10):
    cur.execute("insert into tablica(number) values(?)", [i+1])
conn.commit()

cur.execute("delete from tablica where id==6")
conn.commit()

cur.execute("update tablica set name=? where id=50", ["Lexa"])
conn.commit()



cur.execute("select * from tablica where id>2")
result = cur.fetchall()
print(result)
