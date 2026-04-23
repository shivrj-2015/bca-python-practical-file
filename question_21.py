# Import sqlite3 module (used for database operations)
import sqlite3

# Step 1: Connect to database
# If database does not exist, it will be created automatically
conn = sqlite3.connect("student.db")

# Step 2: Create a cursor object (used to execute SQL commands)
cursor = conn.cursor()

# Step 3: Create table using SQL query
# IF NOT EXISTS prevents error if table already exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER
)
""")

# Step 4: Commit changes (save table)
conn.commit()

# Step 5: Close the connection
conn.close()

print("Database connected and table created successfully!")