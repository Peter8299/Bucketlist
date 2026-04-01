import mysql.connector as sql
import csv
import datetime as dt
db=""
while True:
    #cursor 1
    cn1=sql.connect(host="localhost",user="TOBOADDED",passwd="TOBEADDED")
    cur1=cn1.cursor()
    cur1.execute("create database if not exists bucketlist")
    cur1.execute("use bucketlist")
    cur1.execute("create table if not exists ENTERTAINMENT(SNO int primary key,NAME varchar(70) not null,TYPE varchar(20) not null,STATUS varchar(20) not null default 'Planned' ,RATING decimal(3,2) not null,CATEGORY varchar(150) not null,NOTE varchar(100))")
    cur1.execute("create table if not exists ANIME(SNO int primary key,NAME varchar(70) not null,TYPE varchar(20) not null,STATUS varchar(20) not null default 'Planned' ,RATING decimal(3,2) not null,CATEGORY varchar(150) not null,NOTE varchar(100))")
    cur1.execute("create table if not exists MANGA(SNO int primary key,NAME varchar(70) not null,TYPE varchar(20) not null,STATUS varchar(20) not null default 'Planned' ,RATING decimal(3,2) not null,CATEGORY varchar(150) not null,NOTE varchar(100))")
    cur1.execute("create table if not exists CARTOON(SNO int primary key,NAME varchar(70) not null,TYPE varchar(20) not null,STATUS varchar(20) not null default 'Planned' ,RATING decimal(3,2) not null,CATEGORY varchar(150) not null,NOTE varchar(100))")
    cur1.execute("create table if not exists GAMES(SNO int primary key,NAME varchar(70) not null,TYPE varchar(20) not null,STATUS varchar(20) not null default 'Planned' ,RATING decimal(3,2) not null,CATEGORY varchar(150) not null,NOTE varchar(100))")

    def changetn():
        global tn
        tn=input("Enter the name of the Table : ")

    def add1():
        global cn1,cur1
        name=input("Enter the name of the Item : ")
        typ=input("Enter the type of the Item : ")
        sta=input("Enter the Status of the Item : ")
        rat=float(input("Enter the rating of the Item : "))
        cate=input("Enter the Categories of the Item : ")
        cur1.execute("select max(sno) from "+tn)
        sno=cur1.fetchone()
        if sno[0]==None:
            cur1.execute("insert into "+tn+" values({},'{}','{}','{}',{},'{}')".format(0,name,typ,sta,rat,cate))
        else:
            cur1.execute("insert into "+tn+" values({},'{}','{}','{}',{},'{}')".format(sno[0]+1,name,typ,sta,rat,cate))                
        cn1.commit()

    def mass1():
        global cn1,cur1
        rec=eval(input("Enter the info in nested list [[NAME,TYPE,STATUS,RATING,CATEGORY]]:"))
        for i in range(len(rec)):
            cur1.execute("select max(sno) from "+tn)
            sno=cur1.fetchone()
            name,typ,sta,rat,cate=rec[i]
            if sno[0]==None:
                cur1.execute("insert into "+tn+" values({},'{}','{}','{}',{},'{}')").format(1,name,typ,sta,rat,cate)
            else:
                cur1.execute("insert into "+tn+" values({},'{}','{}','{}',{},'{}')").format(sno[0]+1,name,typ,sta,rat,cate)
            cn1.commit()

    def mass2():
        global cn1,cur1
        name=input("Enter the Names in list format : ")
        typ=input("Enter the Type in list format : ")
        sta=input("Enter the Status in list format : ")
        rate=float(input("Enter the Rating in list format : "))
        cate=input("Enter the Categories in list format : ")
        for i in range(len(name)):
            cur1.execute("select max(sno) from "+tn)
            sno=cur1.fetchone()
            if sno[0]==None:
                cur1.execute("insert into "+tn+" values({},'{}','{}','{}',{},'{}')").format(0,name[i],typ[i],sta[i],rate[i],cate[i])
            else:
                cur1.execute("insert into "+tn+" values({},'{}','{}','{}',{},'{}')").format(sno[0]+1,name[i],typ[i],sta[i],rate[i],cate[i])
            cn1.commit()

    def import1():
        global cn1,cur1
        dng=input("Enter the file directory : ")
        f1=open(dng,"r")
        data=csv.reader(f1)
        for i in data:
            cur1.execute("insert into "+tn+" values({},'{}','{}','{}',{},'{}')").format(i[0],i[1],i[2],i[3],i[4],i[5])
        cn1.commit()
        f1.close()
            
    def export():
        global cn1,cur1
        dng=input("Enter the file directory : ")
        f1=open(dng,"w")
        w=csv.writer(f1)
        cur1.execute("select * from "+tn)
        data=cur1.fetchall()
        for i in data:
            w.writerow(i)
        f1.close()

    def view():
        global cn1,cur1
        try:
            cur1.execute("select * from "+tn)
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count," *************************************")
        except:
            print("ERROR : \nKya kar raha hai bhai? ; ganja wanja pee rekha hai kya??☠")
            
    def search():
        global cn1,cur1
        print("Search by:\n 1.By Name \n 2.By Serial number \n 3. By Type \n 4. By Status \n 5.By Category")
        a=int(input("(1\2\3\4\5) : "))
        if a==1:
            name=input("Enter the Name : ")
            cur1.execute("select * from "+tn+" where name like '"+name+"%'")
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count," *************************************")
        if a==2:
            sno=int(input("Enter the Serial number : "))
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count," *************************************")        
        if a==3:
            typ=input("Enter the Type : ")
            cur1.execute("select * from "+tn+" where type in ("+typ+")")
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count,"*************************************")
        if a==4:
            sta=input("Enter the Status : ")
            cur1.execute("select * from "+tn+" where status='"+sta+"'")
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count,"*************************************")
        if a==5:
            #cate=eval(input("Enter the Categories in (Tuple or List only) : "))
            cate=input("Enter the categories : ")
            cur1.execute("select * from "+tn)
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                if cate in i[5]:
                    print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count,"*************************************")
        else:
            print("Invalid Input ☠")
            
    def editrow():
        global cn1,cur1
        print("Search By \n1.Name \n2.Serial No")
        ch=int(input("(1\2) : "))
        if ch==1:
            name=input("Enter the name : ")
            cur1.execute("select * from "+tn+" where name="+name)
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                if name in i[5]:
                    print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count,"*************************************")
        if ch==2:
            sno=int(input("Enter the Serial number : "))
            cur1.execute("select * from "+tn+" where sno="+str(sno))
            data=cur1.fetchall()
            print("***************************************************************************************")
            print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
            print("***************************************************************************************")
            count=0
            for i in data:
                print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                count+=1
            print("************************* TOTAL RECORD : ",count,"*************************************")

        else:
            print("Record not found")
            print("RETURNING")

    def delete():
        global cn1,cur1
        print("Search By \n1.Name \n2.Serial No")
        ch=int(input("(1\2) : "))
        if ch==1:
            name=input("Enter the name : ")
            cur1.execute("select * from "+tn+"where name="+name)
            data=cur1.fetchall()
            if cur1.rowcount<=0:
                print("No record found")
            else:
                print("***************************************************************************************")
                print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
                print("***************************************************************************************")
                for i in data:
                    print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                print("*"*87)
                dh=input("Are you sure you want to delete? (y/n) : ")
                if dh in "Yy":
                    cur1.execute("delete from "+tn+"where name="+name)
                    cn1.commit()
                    print("Done ; Dusted")               
        if ch==2:
            sno=int(input("Enter the serial no : "))
            cur1.execute("select * from "+tn+" where sno="+str(sno))
            data=cur1.fetchall()
            if cur1.rowcount<=0:
                print("No record found")
            else:
                print("***************************************************************************************")
                print("%5s"%"SNO","%15s"%"NAME","%10s"%"TYPE","%10s"%"STATUS","%10s"%"RATING","%10s"%"CATEGORY")
                print("***************************************************************************************")
                for i in data:
                    print("%5s"%i[0],"%15s"%i[1],"%10s"%i[2],"%10s"%i[3],"%10s"%i[4],"%10s"%i[5])
                print("*"*87)
                dh=input("Are you sure you want to delete? (y/n) : ")
                if dh in "Yy":
                   cur1.execute("Delete from "+tn+"where sno="+str(sno))
                   cn1.commit()
                   print("Done ; Dusted")
        else:
            print("Invalid input")
    while True:
        print("1. CHANGE TABLE")
        print("2. ADD A RECORD")
        print("3. VIEW RECORD LIST")
        print("4. CREATE AN EXPORT")
        print("5. IMPORT A TABLE")
        print("6. SEARCH A RECORD")
        print("7. EDIT AN RECORD")
        print("8. DELETE AN RECORD")
        print("9. FUNCTIONS")
        print("0. EXIT")
        ans=int(input("Enter the CHOICE : "))
        if ans==1:
            changetn()
        elif ans==2:
            print(" 1. Single Input \n 2. Multi Input (1)'NOT SUGGESTED' \n 3. Multi input (2) 'HOT'")
            ia=int(input("Enter the choice :"))
            if ia==1:
                add1()
            elif ia==2:
                mass1()
            elif ia==3:
                mass2()
        elif ans==3:
            view()
        elif ans==4:
            export()
        elif ans==5:
            import1()
        elif ans==6:
            search()
        elif ans==7:
            editrow()
        elif ans==8:
            delete()
        elif ans==9:
            print(":----------FUNCTIONS----------:\nCreats and manuplates with multiple tables in a single database each table deals with different types of data. Actally it a working bucketlist(To-Do list) with different purposes.")
        elif ans==0:
            break