import sqlite3 # built in, need to import sqlite
con = sqlite3.connect("tutorial.db") # creates a database connection, this creates it implicitly i believe

cur = con.cursor() # creates a cursor so you can go through execute SQL statements

# lowkey no need to do all this, I opened a SQL database using DB browser for SQlite





