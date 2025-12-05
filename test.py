
import sqlite3
con = sqlite3.connect('users.db')
cur = con.cursor()
cur.execute("INSERT INTO users(username,password,flag) VALUES('mohamed','mypass','CTF{new_flag}')")
con.commit()
con.close()
print("User added successfully")
