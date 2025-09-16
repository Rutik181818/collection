school=[{"id":1,"name":"Alice","Age":20,"Grade":"A+","birthdate":"2005-05-23","subject":"Math, Science"}]



while True:
    print("\nwelcome to the Student Data Organizer!\n")

    print("select an option:")
    print("1. add student")
    print("2. Display All students")
    print("3. Update student Information")
    print("4. Delete student ")
    print("5. Display subjects offered")
    print("6. Exit")

    Choice=input("\nEnter your Choice\n")

    if(Choice == "1"):
        id=len(school)+1
        name1= input("enter your name:")
        Age2= int(input("enter your age:"))
        Grade3=input("Enter your grade:")
        birthDate4=input("Enter your Date of Birth (YYYY-MM-DD):")
        subject5=input("Enter your subjects (comma-separated):")

        school.append({"id":id,"name":name1,"Age":Age2,"Grade":Grade3,"birthdate":birthDate4,"subject":subject5})

        print("student added successfully!")
   
    elif(Choice == "2"):
       
        if(school == []):
            print("No student data found")
        else:
            for s in school:
                print("id:",s["id"],"name:",s["name"],"Age:",s["Age"],"Grade:",s["Grade"],"Date of Birth:",s["birthdate"],"Subjects:",s["subject"])
 

    elif(Choice == "3"):
        sId = int(input("enter student id to update "))

        for s in school:
            if(s["id"] == sId):
                s["name"] =input("enter new student data to update ")
                s["Age"] =int(input("enter student Age to update "))
                s["Grade"] =input("enter new Grade to update ")
                s["birthdate"] =input("enter new student birth-date to update ")
                s["subject"] =input("enter new subject to update ")
                print("student data updated")
                break
        else:
            print("student not found")            

    elif(Choice == "4"):
        sId = int(input("enter student id to delete "))
        for s in school:
            if(s["id"]==sId):
                school.remove(s)
                print("student data deleted")
                break
        else:
            print("student not found")
    elif(Choice == "5"):
        if not school:
            print("No student data found")
        else:
            subjects_set = set()
            for s in school:
                subjects = s["subject"].split(",")
                for subj in subjects:
                    subjects_set.add(subj.strip())
            print("Subjects offered:")
            for subj in subjects_set:
                print(subj)

   
    elif(Choice == "6"):
        print("good bye")
        break;      

    else:
        print("invalid choice, choose correctly")            



    
                             