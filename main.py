#----------------------------------------------------
#--DataBase => Sqlite => Create DataBase And Connect --
#-------------------------------------------------------
# - Connect
# - Excute
# - Close

#import sqlite Module
import sqlite3

#Create DataBase and Conect 

db = sqlite3.connect("app.db")

#Create Table and fildes
db.execute(
     "create table if not exists skills (name text, progress integer, user_id integer)")

#Close DataBase
db.close()
