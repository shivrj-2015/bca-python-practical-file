import sqlite3

conn = sqlite3.connect("test.db")
c = conn.cursor()

# Insert
c.execute("INSERT INTO student VALUES(1, 'Ram')")

# Select
for row in c.execute("SELECT * FROM student"):
    print(row)

conn.commit()
conn.close()