import sqlite3
def create():
    con=sqlite3.connect("admission.db")
    cur=con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS tableadimissionform( id INTEGER PRIMARY KEY ,studentsname TEXT,fathersname TEXT,email TEXT,password TEXT,gender INTEGER)")
    con.commit()
    con.close()
def view():
    con=sqlite3.connect("admission.db")
    cur=con.cursor()
    cur.execute("SELECT * from tableadimissionform")
    data = cur.fetchall()
    con.close()
    return data
def search(studentsname="",fathersname="", email="",password="",gender="" ):
    con = sqlite3.connect("admission.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM tableadimissionform WHERE  studentsname=? OR fathersname=? OR  email=? OR password=? OR gender=?",(studentsname,fathersname,email,password,gender))
    data = cur.fetchall()
    con.close()    
    return data
def submit(studentsname,fathersname,email,password,gender):
    con=sqlite3.connect("admission.db")
    cur=con.cursor()
    cur.execute("INSERT INTO tableadimissionform VALUES(NULL,?,?,?,?,?)",(studentsname,fathersname,email,password,gender))
    con.commit()
    con.close()
def update(id,studentsname,fathersname,email,password,gender):
    con=sqlite3.connect("admission.db")
    cur=con.cursor()
    cur.execute("UPDATE tableadimissionform SET  studentsname=?,fathersname=?,email=?,password=?,gender=? WHERE id=?",(studentsname,fathersname,email,password,gender,id))
    con.commit()
    con.close()
def delete(id):
    con = sqlite3.connect("admission.db")
    cur = con.cursor()
    cur.execute("DELETE FROM tableadimissionform WHERE id=?",(id,))
    con.commit()
    con.close()
create()                
    
    


    
    
