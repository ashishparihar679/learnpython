import mysql.connector
mydb=mysql.connector.connect(
    host="localhost",   
    port=3306,
    user="root",
    password="1234",
    database="Student_db"
)
# mycurser=mydb.cursor()
cursor_obj=mydb.cursor()

# # mycurser.execute("show databases")
# # for i in mycurser:
# #     print(i)
# id=int(input("enter your id"))
# name=input("enter your name")
# address=input("enter your address")
# sql="insert into ib18 (id,name,address) values(%s,%s,%s) "
# value=[id,name,address]
# mycurser.execute(sql,value)
# mydb.commit()
# print("inserted")


# CRUD
# cursor_obj.execute("show databases")
# for i in cursor_obj:
#     print(i)

# cursor_obj.execute("create database Student_db")
# print("DATABASE CREATED")

# 1st way of creating table
# cursor_obj.execute("create table Student_db.info1(Name varchar(30),Age int(3),Gender varchar(10))")
# print("TABLE CREATED")


# 2st way of creating table
# cursor_obj.execute("create table Student_db.info2(Name varchar(30),Age int(3),Gender varchar(10))")
# print("TABLE info2 CREATED")

# inserting single records
cursor_obj.execute("insert into info1(Name,Age,Gender) values('john',23,'Male')")
mydb.commit()
print("DATA GOT INSERTED")
