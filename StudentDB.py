#from urllib import request

from flask import Flask ,render_template_string,request
from pymongo import MongoClient

app=Flask(__name__)

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["school_db"]
collection = db["students"]

@app.route('/student', methods=['GET', 'POST'])
def student():
    if request.method == 'POST':
        name = request.form['name']
        mark = int(request.form['mark'])

        # Save to list as a dictionary
        #students.append({"name": name, "mark": mark})

        # Save to MongoDB
        collection.insert_one({"name": name, "mark": mark})


        links = "<br><a href='/student'>Add More</a> | <a href='/students'>View All</a>"
        return f"Student {name} with {mark} marks added! {links}"

            #f"Student {name} scored {mark} marks and has been added! {output}"

    # Show the form
    return render_template_string('''
        <h2>Enter Student Info</h2>
        <form method="post">
            Name: <input name="name"><br>
            Mark: <input name="mark"><br>
            <input type="submit" value="Submit">
        </form>
        <a href="/students">List of Students<a/>
    ''')

@app.route('/students')
def view_students():
    if not student:
        return " No students found yet.<br/><a href='/student'>Enter Student name and marks.<a/>"

    output = "<h2>Sorted Student List</h2><ul>"

    #sorted_student_list = sorted(students, key=lambda k: k["mark"], reverse=True)

    db_sorted_student_list = collection.find().sort([('mark', -1)])
    for stud in db_sorted_student_list:
        output += f"<li>{stud['name']} — {stud['mark']} marks</li>"
    output += "</ul>"
    output += "<a href='/student'>Enter Student name and marks.<a/>"
    return output

@app.route('/')
def Home():

    return "<a href='/student'>Enter Student name and marks.</a>"


if __name__ == "__main__":
    app.run(debug=True)