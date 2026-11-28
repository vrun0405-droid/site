from flask import Flask, render_template, session, redirect, request
import sqlite3, os
from datetime import  datetime
from werkzeug.utils import secure_filename
conn=sqlite3.connect("social.db", check_same_thread=False)
cur = conn.cursor()
social = Flask(__name__)
social.secret_key="secret"

# cur.execute("""
# create table if not exists users(
# id integer primary key autoincrement, name text, second_name text, email text, password text, birth_date date, gender text, country text
# )
# """)
# conn.commit()

# cur.execute("""
# create table if not exists posts(
# id integer primary key autoincrement, publish_date date, title text, content text, author text, picture text
# )
# """)
# conn.commit()

# cur.executescript("""
# drop table if exists admin;
# create table if not exists admin(
# id integer primary key,
# foreign key (id) references users(id)
# )
# """)
# conn.commit()

# cur.execute("""
# create table if not exists subscriptions(
#     id integer primary key autoincrement, follower_id integer, followed_id integer, 
#     foreign key (follower_id) references users(id), 
#     foreign key (followed_id) references users(id)
# )
# """)
# conn.commit()

def add_user(name, second_name, email, password, birth_date, gender, country):
    cur.execute("insert into users(name, second_name, email, password, birth_date, gender, country) values(?,?,?,?,?,?,?)", [name, second_name, email, password, birth_date, gender, country])
    conn.commit()

def add_new_post(publish_date, title, content, author, picture, genres):
    cur.execute("insert into posts(publish_date, title, content, author, picture, genres) values(?, ?, ?, ?, ?, ?)", [publish_date, title, content, author, picture, genres])
    conn.commit()

def add_admin(user_id):
    cur.execute("insert into admin (id)  values(?)", [user_id])
    conn.commit()

def search_id(user_id):
    cur.execute("select * from users where id == ?", [user_id])
    user = cur.fetchone()
    return user

def search_email(email):
    cur.execute("select * from users where email == ?", [email])
    user2 = cur.fetchone()
    return user2

def get_posts(limit=10):
    cur.execute("select * FROM posts limit ?", [limit])
    return cur.fetchall()

def get_my_posts(username, limit=10):
    cur.execute("select * FROM posts where author == ? limit ?", [username, limit])
    return cur.fetchall()

def delete_post(post):
    cur.execute("delete from posts where id == ?", [post])
    conn.commit()

def add_bio(bio, email):
    cur.execute("update users set bio = ? WHERE email = ?", [bio, email])
    conn.commit()

def get_bio(email):
    cur.execute("select bio from users where email=?", [email])
    return cur.fetchone()[0]

def search_user(username):
    cur.execute("select * from users where name=?", [username])
    return cur.fetchone()

def follow(follower_id, followed_id):
    cur.execute("insert into subscriptions(follower_id, followed_id) values(?, ?)", [follower_id, followed_id])
    conn.commit()

def unfollow(follower_id, followed_id):
    cur.execute("delete from subscriptions where follower_id = ? and followed_id = ?", [follower_id, followed_id])
    conn.commit()

def check_following(follower_id, followed_id):
    cur.execute("select * from subscriptions where follower_id = ? and followed_id = ?", [follower_id, followed_id])
    return cur.fetchone() is not None

def get_my_post_genre(genres):
    cur.execute("select * from posts where genres=?", [genres])
    return cur.fetchall()

def search_posts_subcribor(username):
    user=search_user(username)
    cur.execute("select followed_id from subscriptions where follower_id = ?", [user[0]])
    id_subscribor = cur.fetchall()
    whole_list=[]
    for b in id_subscribor:
        cur.execute("select name from users where id = ?", [b[0]])
        founded_username = cur.fetchone()
        cur.execute("select * from posts where author=?", [founded_username[0]])
        founded_username_posts = cur.fetchall()
        for i in founded_username_posts:
            whole_list.append(i)
    return whole_list

def is_current_user_admin():
    email = session.get("email")
    if not email:
        return False
    user = search_email(email)
    if not user:
        return False
    cur.execute("select 1 from admin where id = ?", [user[0]])
    return cur.fetchone() is not None

@social.route("/")
def all_posts():
    username = session.get("username")
    posts = get_posts()  
    is_admin = is_current_user_admin()
    if username:
        subscribe_posts = search_posts_subcribor(username)
        return render_template("all posts.html", username1=username, posts=posts, subscribe_posts=subscribe_posts, is_admin=is_admin)
    else:
        return render_template("all posts.html", username1=username, posts=posts, is_admin=is_admin)

@social.route("/registration/", methods=["GET","POST"])
def registration():
    if request.method=="POST":
        name = request.form.get("name")
        second_name = request.form.get("second_name")
        email = request.form.get("email")
        password = request.form.get("password")
        birth_date = request.form.get("birth_date")
        gender = request.form.get("gender")
        country = request.form.get("country")
        user = search_email(email)
        if user is None:
            add_user(name, second_name, email, password, birth_date, gender, country)
            session["username"] = name
            session["email"] = email
            return redirect("/")
        else:
            print("Такой пользователь уже есть!")
    return render_template("registration.html")

@social.route("/login/", methods=["GET","POST"])
def login():
    if request.method=="POST":
        email = request.form.get("email")
        password = request.form.get("password")
        user = search_email(email)
        if user is None:
            # print("Такого пользователя не существует!")
            return render_template("login.html", error = "Такого пользователя не сущетсвует!")
        elif user[4] != password:
            # print("Неверный пароль!")
            return render_template("login.html", error = "Неверный пароль!")
        else:
            session["username"] = user[1]
            session["email"] = user[3]
            return redirect("/")
    return render_template("login.html")

@social.route("/profile/")
def profile():
    my_posts = get_my_posts(session["username"])
    user = search_email(session["email"])
    bio1 = get_bio(session["email"])
    return render_template("profile.html", user = user, posts=my_posts, username1=session.get("username"), bio_user=bio1)

@social.route("/logout/")
def logout():
    session.clear()
    return redirect("/")

@social.route("/profile/add_post/", methods = ["GET","POST"])
def add_post():
    if request.method == "POST":
        image = request.files["картинка"]
        title = request.form.get("заголовок")
        content = request.form.get("контент")
        genres = request.form.get("genres")
        picture = secure_filename(image.filename)
        image.save(os.path.join("backend/static/pictures", picture))
        username = session.get("username")
        date = datetime.now().strftime("%d.%m.%Y %H:%M")
        add_new_post(date, title, content, username, picture, genres)
        return redirect("/")
    return render_template("create.html")

@social.route("/profile/update_avatar/", methods = ["GET","POST"])
def update_avatar():
    if request.method == "POST":
        file = request.files.get("смена_аватара")
        file.save(os.path.join("backend/static/avatar", secure_filename(file.filename)))

        email = session.get("email")
        cur.execute("update users set profile_pictures = ? WHERE email = ?", [secure_filename(file.filename), email])
        conn.commit()
        return redirect("/profile/")

@social.route("/profile/add_bio/", methods=["GET", "POST"])
def update_bio():
    if request.method == "POST":
        bio = request.form.get("bio")
        email = session.get("email")
        add_bio(bio, email)
        return redirect("/profile/")

@social.route("/del_post/<int:post_id>")
def del_post(post_id):
    # delete_post(post_id)
    # return redirect("/")
    if "email" not in session:
        return redirect("/login/")
    cur.execute("SELECT author FROM posts WHERE id = ?", [post_id])
    post = cur.fetchone()
    if post is None:
        return redirect("/")
    username = session.get("username")
    if post[0] == username or is_current_user_admin():
        delete_post(post_id)
    return redirect("/")

@social.route("/search_users/<string:username>")
def search_users(username):
    user_info = search_user(username)
    posts = get_my_posts(username)
    is_following = False
    if "email" in session and user_info:
        current_user = search_email(session["email"])
        if current_user:
            is_following = check_following(current_user[0], user_info[0])

    return render_template("other_profile.html", user_info = user_info, posts = posts, username1=session.get("username"), is_following=is_following)

@social.route("/genres/<string:genres>")
def search_post(genres):
    username = session.get("username")
    posts = get_my_post_genre(genres) 
    return render_template("all posts.html", username1=username, posts=posts)

# @social.route("/search_p%p/<string:search>")
# def search_p&p.():

@social.route("/follow/<int:user_id>")
def follow_to_user(user_id):
    if "email" not in session:
        return redirect("/login/")
    current_user = search_email(session["email"])
    print(current_user, session["email"])
    if current_user:
        print("follow")
        follow(current_user[0], user_id)
    return redirect("/")

@social.route("/unfollow/<int:user_id>")
def unfollow_to_user(user_id):
    if "email" not in session:
        return redirect("/login/")
    current_user = search_email(session["email"])
    if current_user:
        unfollow(current_user[0], user_id)  
    return redirect("/")

@social.route("/search", methods=["GET"])
def search():
    content_in_search = request.args.get("search", "").lower()
    # cur.execute("select * from posts where lower(title) LIKE ? or lower(content) LIKE ? or lower(author) LIKE ? or lower(genres) LIKE ?", [f"%{content_in_search}%", f"%{content_in_search}%", f"%{content_in_search}%", f"%{content_in_search}%"])
    # cur.execute("select * from posts where title LIKE ? collate nocase or content LIKE ? collate nocase or author LIKE ? collate nocase or genres LIKE ? collate nocase", [f"%{content_in_search}%", f"%{content_in_search}%", f"%{content_in_search}%", f"%{content_in_search}%"])
    cur.execute("select * from posts")
    posts = cur.fetchall()
    posts = [post for post in posts 
             if content_in_search in post[1].lower() 
             or content_in_search in post[2].lower() 
             or content_in_search in post[3].lower()
             or content_in_search in post[4].lower()
             or content_in_search in post[5].lower()
             or (content_in_search in post[6].lower() if post[6] != None else "")
             ]
    username = session.get("username")
    subscribe_posts = search_posts_subcribor(username) if username else[]
    return render_template("all posts.html", username1=username, posts=posts, subscribe_posts=subscribe_posts)

print(social.url_map)
if __name__=="__main__":
    social.run()