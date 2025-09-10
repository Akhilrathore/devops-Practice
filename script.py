import os
print("File saved at:", os.getcwd())

def file_writer(line) :
    with open("Student.txt", "w") as w :
        w.write(line)

def getinfo():
    nm = input('name ')
    mrk = int(input('mark '))
    return {"name": nm, "mark": mrk}


def assign_grade(mark):
    if mark > 90:
        return '"A" Grade'
    elif mark >= 80:
        return '"B" Grade'
    elif mark >= 70:
        return '"C" Grade'
    elif mark >= 60:
        return '"D" Grade'
    else:
        return '"F" Grade'

def greade_print(name, mark):
    grade = assign_grade(stud["mark"])
    print(f'Student Name:{name}, Marks: {mark}, Grade: {grade}')

def menu():
    print('\n==== MENU ====')
    print('1. Add a new student and grade')
    print("2. Update an existing student's grade")
    print('3. Print all student grades')
    print('4. Print all student grades in Sorting(high-low)')
    print('5. Enter Student name to Search')
    print('6. Exit')

def chker(mylst):
    if not mylst:
        print('\n>< >< >< >< >< \nNo Student found, plz add Student first.\n>< >< >< >< >< ')
        return True
    return None

mylst = []
sortedmylst =[]

while True:
    menu()
    choice=int(input('Enter choice(1-5):'))
    if choice == 1:
#            total = int(input('enter student count:'))
#            for i in range(total):
                mylst.append(getinfo())
                file_writer(str(mylst))
    elif choice == 2:
        if chker(mylst):
            continue
        for stud in mylst:
            option=input('Do you want to update Grade of :',stud['name'], '\n Yes=Y / No=N:')
            if option =='y' or option == 'Y' :
                updated_mark=int(input('Enter updated marks:'))
                stud['mark']=updated_mark
                print(f'{stud["name"]} marks updated !!!')
            else :
                print('Noted, No updation made !!!')

    elif choice ==3:
        if chker(mylst):
            continue
        for stud in mylst:
            if mylst is None:
                print('No Student found, plz add Student first.')
                break
            greade_print(stud["name"], stud["mark"])

    elif choice ==4:
        if chker(mylst):
            continue
        sortedlist = sorted(mylst, key=lambda k: k["mark"], reverse=True)
        for stud in sortedlist:
            greade_print(stud["name"], stud["mark"])

    elif choice== 5 :
        if chker(mylst):
            continue
        search_name=input('Enter Student name to search.')
        for stud  in mylst :
            if stud == search_name :
                print('Student ',stud["name"], ' is found.')
                print("with Student's Marks: ",stud['mark']," and Greade: ", stud['mark'])
            else:
                print('Student not found')

    elif choice== 6 :
        print('Thank for using program.')
        break
    else :
        print('==========================\nPlz select a Number from choice\n==========================')


        



'''    for stud in sortedlist:
        grade=assign_grade(stud["mark"])
        print(f'Student Name:{stud["name"]}, Marks: {stud["mark"]}, Grade: {grade}')

'''


