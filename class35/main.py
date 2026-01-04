import os 
file_name="data.txt"

def add_student():
    roll=input("Enter roll number : ")
    name=input("Enter name : ")
    marks=input("Enter mareks : ")
    with open(file_name,"a") as f:
        f.write(f"{roll} , {name},{marks} \n")
    print("Student record successfuly added")

def view_student():
    if not os.path.exists(file_name):
        print("No record found")
        return
    with open(file_name,"r") as f:
        print("\n--- Student record---")
        print(f.read())

def search_student():
    roll_search=input("enter roll no to search")
    found=False
    with open(file_name,"r") as f:
        for line in f:
            roll,name,marks=line.strip().split(",")
            if roll==roll_search:
                print(f"Found > Roll:{roll},Name:{name},Marks :{marks}")
                found=True
                break
            if not found:
                print("Student not found")

def delete_student():
      roll_delete=input("enter roll no to delete")
      found=False
      with open(file_name,"r") as f:
        lines=f.readlines()

        with open(file_name,"r") as f:
            for line in lines:
               roll,name,marks=line.strip().split(",")
            if roll !=roll_delete:
                f.write(line)
            else:
                found=True
      if found:
        print("Student record deleted")
      else:
        print("student not found")


while True:
    print("\n=== Student Record System")

    print("1 : Add Student")
    print("2 : View Student")
    print("3 :Search Student")
    print("4 : Delete Student")
    print("5 :Exit")

    choice=input("Enter your choice:")
    if choice == "1":
        add_student()
    elif choice=="2":
        view_student()
    elif choice=="3":
        search_student()
    elif choice=="4":
        delete_student()
    elif choice=="5":
        print("exit program")
        break
    else:
        print("wrong choice")

