import sqlite3
conn = sqlite3.connect("baza.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
create table if not exists users(
id integer primary key autoincrement, имя text, почта text unique, возраст integer
)""")
conn.commit()

cur.execute("""
create table if not exists products(
id integer primary key autoincrement, название text unique, цена float, описание text 
)""")

cur.execute("""
create table if not exists sells(
id integer primary key autoincrement, id_товара integer , id_пользователя integer, количество integer, 
foreign key (id_товара) references products(id),
foreign key (id_пользователя) references users(id)
)""")
conn.commit()

# new_users = [
#     ('Алексей', 'aleksei@gmail.com', 45),
#     ('Мария', 'maria@mail.ru', 23),
#     ('Иван', 'ivan@yandex.ru', 34),
#     ('Ольга', 'olga@outlook.com', 15),
#     ('Дмитрий', 'dima@rambler.ru', 42),
#     ('Елена', 'elena@yahoo.com', 56)
# ]
# for r in new_users:
#     cur.execute("insert into users(имя, почта, возраст) values(?, ?, ?)", r)
# conn.commit()

# products = [
#     ('Хлеб', 50.00, 'Свежий белый хлеб.'),
#     ('Молоко', 90.00, 'Пастеризованное 2.5%.'),
#     ('Сыр', 250.00, 'Российский твердый.'),
#     ('Чай', 120.00, 'Черный листовой.'),
#     ('Кофе', 350.00, 'Растворимый сублимированный.'),
#     ('Сахар', 80.00, 'Белый песок 1кг.')
# ]
# for i in products:
#     cur.execute("insert into products(название, цена, описание) values(?, ?, ?)", i)
# conn.commit()

# new_sells = [(1,1,25.5),
#             (2,1,120.0),
#             (3,2,7.35),
#             (4,4,15.0),
#             (5,1,40.0),
#             (6,6,50.0)]
# for s in new_sells:
#     cur.execute("insert into sells(id_товара, id_пользователя, количество) values(?, ?, ?)", s)
# conn.commit()

cur.execute("select id,имя from users")
result = cur.fetchall()
print(result)
a = int(input("Введите id любого покупателя: "))
cur.execute("select количество,id_товара from sells where id_пользователя=?", [a])
result2 = cur.fetchall()
print(result2)
for b in result2:
    cur.execute("select название from products where id=?", [b[1]])
    result3 = cur.fetchall()
    print(result3[0][0], b[0])
    

# a = int(input("Введите id любого покупателя: "))
# try: 
#     cur.execute("select название from products,sells from количество")
#     result2 = cur.fetchall()
#     a = int(input("Введите id любого покупателя: "))
#     print(result2[a])
# except ValueError:
#     print("Введите коректно id покупателя!")


# cur.execute("select название from products,sells from количество")
# result2 = cur.fetchall()
# a = int(input("Введите id любого покупателя: "))
# if a == int:
#     print(result2[a])
# elif a != int:
#     print("Введите коректно id покупателя!")
# else:
#     print("Пользователя с таким id не существует.")