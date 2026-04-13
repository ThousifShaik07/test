import mysql.connector

mydb = mysql.connector.connect(host = "localhost",user = "root", passwd = "12345",database = "tcs")

print("Connect!")

mycursor = mydb.cursor()                 #like pointing
mycursor.execute("select * from student")       #To write a Query

result = mycursor.fetchall()   # work like same but we are storing the data in the another object


for i in result:
    print(i)