import sqlite3

conn = sqlite3.connect("test.db")
c = conn.cursor()

try:
    c.execute("INSERT INTO student VALUES(2, 'Shyam')")
    conn.commit()   # save
except:
    conn.rollback() # undo

conn.close()