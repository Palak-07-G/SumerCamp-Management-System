import keyboard

import mysql.connector as m

con= m.connect(host='localhost',
               user='root',
               password='Palak@123',
               #database='summercamp',
               charset='utf8')
cur=con.cursor()

cur.execute("create database if not exists summercamp")
cur.execute("use summercamp")


cur.execute("create table if not exists activities (actcode char(30),\
actname varchar (30),teachercode char(30))")
cur.execute("create table if not exists teachers \
(teachercode char(30),teachername varchar (30),actcode char(30))")
cur.execute("create table if not exists students \
(stid char(30),stname varchar (30),phno char(30),ad varchar(50),age int,actcode char(30))")
cur.execute("insert into teachers values\
('T001','Sonika Gupta','A001'),('T002','Swati Khanna','A002'),\
('T003','Sunil','A003'),('T004','Anupma Rawat','A004')")
cur.execute("insert into activities values('A001','Coding','T001'),\
('A002','English Debate','T002'),('A003','Basketball','T003'),('A004','Badminton','T004')")
cur.execute("insert into students values\
('S001','Meenal Sharma','9700000000','DU-79 Pitam Pura',15,'A001'),\
('S002','Shaurya Shrivastava','9600000000','CC-87 Azadpur',14,'A002'),\
('S003','Krrish Kamboj','9800000000','AG-65 AL market',17,'A003'),\
('S004','Lipakshi Juneja','9900000000','CC-67 Shalimar Bagh',16,'A004')")
def isRecordFoundForQuery(query):
    cur.execute(query)
    d = cur.fetchall()
    recordFound = len(d) != 0
    return recordFound

def getAppendQueryForActivitiesTable():
    co=input("Enter activity code : ")
    na=input("Enter activity name : ")
    tco=input("Enter teacher's code : ")

    teacherQuery = "Select * from teachers where teachercode=('{}')".format(tco)
    recordFound = isRecordFoundForQuery(teacherQuery)

    queries = []

    if not recordFound:
        print ("\n No teacher found in teachers table with the teacher code as " + tco)
    else:
        q="insert into activities values('{}','{}','{}')".format(co,na,tco)
        queries.append(q)

    return queries

def getAppendQueryForTeachersTable():
    tco=input("Enter teacher's code : ")
    tna=input("Enter teacher's name : ")
    ph=input("Enter teacher's activity code : ")
    queries = []
    q="insert into teachers values('{}','{}','{}')".format(tco,tna,ph)

    queries.append(q)

    return queries

def getAppendQueryForStudentsTable():
    stid=input("Enter student id : ")
    stname=input("Enter student's name : ")
    phno=input("Enter student's phone number : ")
    ad=input("Enter address of student : ")
    age=int(input("Enter age of student : "))
    actcode=input("Enter activity code of student : ")

    activityQuery = "Select * from activities where actcode=('{}')".format(actcode)
    recordFound = isRecordFoundForQuery(activityQuery)

    queries = []

    if not recordFound:
        print("\n No activity found in activities table with activity code as " + actcode)
    else:
        q="insert into students values('{}','{}','{}','{}',{},'{}')"\
           .format(stid,stname,phno,ad,age,actcode)
        queries.append(q)

    return queries

def getTableName(x: int):
    if x == 1:
        return "teachers"
    elif x == 2:
        return "activities"
    elif x == 3:
        return "students"

def appendRecord(tableNameinInt):
    tableName = getTableName(tableNameinInt)
    while True:
        appendQueries = []
        if tableName == "activities":
            appendQueries = getAppendQueryForActivitiesTable()
        elif tableName == "teachers":
            appendQueries = getAppendQueryForTeachersTable()
        elif tableName == "students":
            appendQueries = getAppendQueryForStudentsTable()

        if len(appendQueries) != 0:
            for query in appendQueries:
                cur.execute(query)
            con.commit()
            print("\nappend operation complete\n")

        st = input("\nWant to enter more records in table " + tableName +\
                   " (Y[yes]/N[no]) ? : ")
        if st in 'nN':
            break

def getActivityWhereClause():
    print("\n1.actcode\n2.actname\n3.teachercode")
    a=(input("Enter choices between 1-3. Use comma to separate multiple choices : "))
    #print (a)
    filteredItems = a.split(",")
    #print(filteredItems)
    filterList = []
    for x in filteredItems:
        filterList.append(int(x))
    #print(filterList)

    whereClause = ""
    for item in filterList:
        if item == 1:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter  actcode ")
            whereClause += "actcode=('{}')".format(st)
        elif item == 2:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter actname ")
            whereClause += "actname=('{}')".format(st)
        elif item == 3:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter teachercode ")
            whereClause += "teachercode=('{}')".format(st)
    #print(whereClause)

    return whereClause

def getTeachersWhereClause():
    print("\n1.teachercode\n2.teachername\n3.actcode")
    a=(input("Enter choices between 1-3. Use comma to separate multiple choices : "))
    #print (a)
    filteredItems = a.split(",")
    #print(filteredItems)
    filterList = []
    for x in filteredItems:
        filterList.append(int(x))
    #print(filterList)

    whereClause = ""
    for item in filterList:
        if item == 1:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter  teachercode ")
            whereClause += "teachercode=('{}')".format(st)
        elif item == 2:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter teachername ")
            whereClause += "teachername=('{}')".format(st)
        elif item == 3:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter activity code ")
            whereClause += "actcode=('{}')".format(st)
    #print(whereClause)

    return whereClause

def getStudentsWhereClause():
    print("\n1.stid\n2.stname\n3.phone_no\n4.ad\n5.age\n6.actcode")
    a=(input("Enter choices between 1-6. Use comma to separate multiple choices : "))
    #print (a)
    filteredItems = a.split(",")
    #print(filteredItems)
    filterList = []
    for x in filteredItems:
        filterList.append(int(x))
    #print(filterList)

    whereClause = ""
    for item in filterList:
        if item == 1:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter  stid ")
            whereClause += "stid=('{}')".format(st)
        elif item == 2:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter stname ")
            whereClause += "stname=('{}')".format(st)
        elif item == 3:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter phone_no ")
            whereClause += "phone_no=('{}')".format(st)
        elif item == 4:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter ad ")
            whereClause += "ad=('{}')".format(st)
        elif item == 5:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter age ")
            whereClause += "age=('{}')".format(st)
        elif item == 6:
            if len(whereClause) != 0:
                whereClause += " AND "
            st=input("enter actcode ")
            whereClause += "actcode=('{}')".format(st)
    #print(whereClause)

    return whereClause

def executeAndPrint(query):
    cur.execute(query)
    d=cur.fetchall()
    recordFound = len(d) != 0
    if recordFound:
        for i in d:
            print(i)
    else:
        print("record not found")

def readRecords(tableNameinInt):
    tableName = getTableName(tableNameinInt)
    searchQuery = "Select * from " + tableName
    executeAndPrint(searchQuery)

def act_search(tableNameinInt):
    while True:
        whereClause = ""
        tableName = getTableName(tableNameinInt)
        if tableName == "activities":
            whereClause = getActivityWhereClause()
        elif tableName == "teachers":
            whereClause = getTeachersWhereClause()
        elif tableName == "students":
            whereClause = getStudentsWhereClause()

        if len(whereClause) != 0:
            searchQuery = "Select * from " + tableName + " where " + whereClause
            #print(searchQuery)
            executeAndPrint(searchQuery)

        ch=input("Want to search more records (Y[Yes]/N[NO]) ? : ")
        if ch in 'nN':
            break

def getUpdateQueryForActivitiesTable():
    co = input("Enter activity code : ")
    activityQuery = "Select * from activities where actcode=('{}')".format(co)
    recordFound = isRecordFoundForQuery(activityQuery)

    updateQuery = ""

    if not recordFound:
        print("No activity found with code = " + co)
    else:
        print("Record found. Enter values that need to be modified. \
                 Press Enter if no change is desired")
        setClause = ""

        na =  input("Enter activity name : ")
        if len(na) != 0:
            setClause += "actname=('{}')".format(na)

        tco = input("Enter teacher's code : ")
        if len(tco) != 0:
            teacherQuery = "Select * from teachers where teachercode=('{}')".format(tco)
            recordFound = isRecordFoundForQuery(teacherQuery)
            if recordFound:
                if len(setClause) != 0:
                    setClause += ", "
                setClause += "teachercode=('{}')".format(tco)

        if len(setClause) != 0:
            updateQuery = "Update activities set " + setClause + \
                          " where actcode=('{}')".format(co)

    return updateQuery

def getUpdateQueryForTeachersTable():
    tco = input("Enter teacher's code : ")

    teacherQuery = "Select * from teachers where teachercode=('{}')".format(tco)
    recordFound = isRecordFoundForQuery(teacherQuery)

    updateQuery = ""

    if not recordFound:
        print("No teacher found with code = " + tco)
    else:
        print("Record found. Enter values that need to be modified.\
               Press Enter if no change is desired")
        setClause = ""

        tna = input("Enter teacher's name : ")
        if len(tna) != 0:
            setClause += "Teachername=('{}')".format(tna)

        ph = input("Enter teacher's activity code : ")
        if len(ph) != 0:
            if len(setClause) != 0:
                setClause += ", "
            setClause += "actcode=('{}')".format(ph)

        if len(setClause) != 0:
            updateQuery = "Update teachers set " + setClause + \
                          " where teachercode=('{}')".format(tco)

    return updateQuery

def getUpdateQueryForStudentsTable():
    stid = input("Enter student id : ")

    studentQuery = "Select * from students where stid=('{}')".format(stid)
    recordFound = isRecordFoundForQuery(studentQuery)

    updateQuery = ""

    if not recordFound:
        print("No student found with id = " + stid)
    else:
        print("Record found. Enter values that need to be modified. \
              Press Enter if no change is desired")
        setClause = ""

        stname = input("Enter student's name : ")
        if len(stname) != 0:
            setClause += "stname=('{}')".format(stname)

        phno = input("Enter student's phone number : ")
        if len(phno) != 0:
            if len(setClause) != 0:
                setClause += ", "
            setClause += "phone_no=('{}')".format(phno)

        ad = input("Enter address of student : ")
        if len(ad) != 0:
            if len(setClause) != 0:
                setClause += ", "
            setClause += "ad=('{}')".format(ad)

        age = input("Enter age of student : ")
        if len(age) != 0:
            age = int(age)
            if len(setClause) != 0:
                setClause += ", "
            setClause += "age=('{}')".format(age)

        actcode = input("Enter activity code of student : ")
        if len(actcode) != 0:
            activityQuery = "Select * from activities where actcode=('{}')"\
                            .format(actcode)
            recordFound = isRecordFoundForQuery(activityQuery)
            if recordFound:
                if len(setClause) != 0:
                    setClause += ", "
                setClause += "actcode=('{}')".format(actcode)
            else:
                print("activity code = " + actcode + " is not found. Hence, \
                        it is left unchanged")

        if len(setClause) != 0:
            updateQuery = "Update students set " + setClause + " where stid=('{}')"\
                          .format(stid)

    return updateQuery

def updateRecord(tableNameinInt):
    tableName = getTableName(tableNameinInt)
    updateQuery = ""
    while True:
        if tableName == "activities":
            updateQuery = getUpdateQueryForActivitiesTable()
        elif tableName == "teachers":
            updateQuery = getUpdateQueryForTeachersTable()
        elif tableName == "students":
            updateQuery = getUpdateQueryForStudentsTable()

        if len(updateQuery) != 0:
            cur.execute(updateQuery)
            con.commit()
            print("\nupdate operation complete\n")

        st = input("\nWant to update more records in table " + tableName +\
                   " (Y[yes]/N[no]) ? : ")
        if st in 'nN':
            break

def getDeleteQueryForActivitiesTable():
    co = input("Enter activity code : ")
    activityQuery = "Select * from activities where actcode=('{}')".format(co)
    recordFound = isRecordFoundForQuery(activityQuery)

    deleteQuery = ""

    if not recordFound:
        print("No activity found with code = " + co)
    else:
        print("Record found.")
        deleteQuery = "Delete from activities where actcode=('{}')".format(co)

    return deleteQuery

def getDeleteQueryForTeachersTable():
    tco = input("Enter teacher's code : ")
    teacherQuery = "Select * from teachers where teachercode=('{}')".format(tco)
    recordFound = isRecordFoundForQuery(teacherQuery)

    deleteQuery = ""

    if not recordFound:
        print("No teacher found with code = " + tco)
    else:
        print("Record found.")
        deleteQuery = "Delete from teachers where teachercode=('{}')".format(tco)

    return deleteQuery

def getDeleteQueryForStudentsTable():
    stid = input("Enter student id : ")
    studentQuery = "Select * from students where stid=('{}')".format(stid)
    recordFound = isRecordFoundForQuery(studentQuery)

    deleteQuery = ""

    if not recordFound:
        print("No student found with id = " + stid)
    else:
        print("Record found.")
        deleteQuery = "Delete from students where stid=('{}')".format(stid)

    return deleteQuery

def deleteRecord(tableNameinInt):
    tableName = getTableName(tableNameinInt)
    deleteQuery = ""
    while True:
        if tableName == "activities":
            deleteQuery = getDeleteQueryForActivitiesTable()
        elif tableName == "teachers":
            deleteQuery = getDeleteQueryForTeachersTable()
        elif tableName == "students":
            deleteQuery = getDeleteQueryForStudentsTable()

        if len(deleteQuery) != 0:
            cur.execute(deleteQuery)
            con.commit()
            print("\ndelete operation complete\n")

        st = input("\nWant to delete more records in table " + tableName + \
                   " (Y[yes]/N[no]) ? : ")
        if st in 'nN':
            break

print ('''                       WELCOME TO SECOND HORIZONS SUMMER CAMP
SHSC is situated in the serene area of Pitan Pura of North West Delhi which\
stands forth with it's motto
of providing the best to it's participant establishing an everlasting mark of excellence.\
The camp has
already completed 3 years of success in this field. The camp functions under a\
registered society.The
objective here is to craft socially conscious individual in a stimulating environment.''')
    
print("For accessing and Traversing records\n")
while True:
    print("Press any key to continue.....")
    event = keyboard.read_event()
    if event.event_type == keyboard.KEY_DOWN:
        break
def Main_Menu():
    while True:
        print("\nMENU\n1. Choose a table name\n2. Exit")
        menu = input("Enter your choice, 1 or 2 : ")

        if len(menu) == 0:
            continue

        menu = int(menu)
        if menu == 1:
            print("\nTABLES\n1. teachers\n2. activities\n3. students")

            tableName = 0
            while True:
                tableName = int(input("Enter your choice [1-3] : "))
                if tableName < 1 or tableName > 3:
                    print("\nEnter choice within specified range [1-3].\n")
                else:
                    break

            print('\nOPERATION\n1. Read all records\n2. Append\n3. Search\n4. \
Update\n5. Delete')
            b = int(input("Enter your choice of operation on " + \
                          getTableName(tableName) + " table [1-5] : "))
            if b == 1:
                readRecords(tableName)
            elif b == 2:
                appendRecord(tableName)
            elif b == 3:
                act_search(tableName)
            elif b == 4:
                updateRecord(tableName)
            elif b == 5:
                deleteRecord(tableName)
            else:
                print("invalid input\n")
        if menu == 2:
            break
        else:
            continue

Main_Menu()
