
import mysql.connector as m

dbcon = m.connect(host='127.0.0.1', user='root', password='welcome1234', database='Surabhi_12E', auth_plugin = 'mysql_native_password')
if dbcon.is_connected():
    print("connection established")
cursor = dbcon.cursor()
date = input("enter the date name")
q='update hospital set dateofadmin = "{}" where dateofadmin like "2006-__-__"'.format(date)
cursor.execute(q)
dbcon.commit()
q = 'select * from hospital'
cursor.execute(q)
result = cursor.fetchall()
for i in result:
    print(i,end ="\n")




#    2018-01-01




