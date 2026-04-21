from passlib.hash import bcrypt
from flask_jwt_extended import create_access_token
from core.db import query

def init():
    query("CREATE TABLE IF NOT EXISTS users(username,password,plan,usage)")
    
def register(u,p):
    query("INSERT INTO users VALUES (?,?,?,?)",(u,bcrypt.hash(p),"free",0))

def login(u,p):
    r=query("SELECT password FROM users WHERE username=?",(u,)).fetchone()
    if r and bcrypt.verify(p,r[0]):
        return create_access_token(identity=u)

def get_user(u):
    r=query("SELECT plan,usage FROM users WHERE username=?",(u,)).fetchone()
    return {"plan":r[0],"usage":r[1]} if r else None

def upgrade(u):
    query("UPDATE users SET plan='pro' WHERE username=?",(u,))

def inc_usage(u):
    query("UPDATE users SET usage=usage+1 WHERE username=?",(u,))
