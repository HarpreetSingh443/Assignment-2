Class Grade Organiser
The Class Grade Organiser is a Python application for teachers to manage marks and attendance across multiple subjects. It includes a command-line interface and a Tkinter desktop interface. Both versions can read and write the same JSON file, so a teacher can enter records in one interface and review them in the other.
Features
- Add student records and validate marks and attendance as percentages from 0 to 100 inclusive.
- Search by student ID to see all subjects taken by one student.
- Rename a student across their subjects or edit the mark and attendance for one subject.
- Filter records by subject, rank students by mark and calculate average mark and attendance.
- Display bar charts labelled with student names and IDs.
- Flag records for academic support when the mark is below 40% and attendance support when attendance is below 80%. These are project-defined thresholds.
- Delete one subject record or all records for a student after confirmation.
- Save records to students.json and load them in a later session.
Installation
The project was tested on macOS with Python 3.14.10, Tk 9.0 and Matplotlib 3.11.2. Keep Assignment1.py and GUI.py in the same folder because the GUI imports shared functions from Assignment1.py.

Open a terminal in the project folder and run:
python3 -m venv .venv
source .venv/bin/activate
python -m pip install matplotlib==3.11.2

Running the application
To start the command-line version:
python Assignment1.py

To start the graphical version:
python GUI.py

In the command-line version, enter the number beside the action you want. In the GUI, select a row to fill the editing form, change the relevant fields and click Update selected record.
Example
Add Alex with ID S001 for Maths, with a mark of 80 and attendance of 90. Add English under the same ID with a mark of 60 and attendance of 85. Searching for S001 returns both subjects. Renaming Alex to Alexander updates both records, while changing the Maths mark updates only the Maths record.

Student IDs are case-sensitive, so enter S001 consistently. Subject matching ignores capitalisation, so the organiser rejects a second MATHS record if S001 already has a Maths record.
Saving and loading
Choose Save records before closing the application. Edits take effect in memory immediately and reach the file when you save. Both versions look for students.json in the terminal’s current working directory. Launch them from the same folder to share saved data.

Choose Load records to restore a saved dataset. The application validates the file and asks for confirmation before replacing the current records. If loading fails, the records already open remain available.

I Acknowledge the use of OpenAI to outline errors within the python file. 
