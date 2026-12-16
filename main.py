

Question 1: What is Streamlit and why is it popular for data apps? Explain how to
install it, how to create and run a first app (the command and the default port), and what
the script rerun model means when a user edits the file or clicks a widget.

Answer:

Streamlit is an open-sourse Python framework used to create interactive web applications for data science and machine learning projects. It is popular because it allows developers to build data apps quickly using simple Python code without requiring HTML, CSS, or JavaScript.

Installation;

Streamlit can be installed using the following command:

Pip install streamlit

Creating the First Streamlit App:

Create a python file named app.py and write the following code:

Import streamlit as st

st.title(“My First streamlit App”)
st.write(“Welcome to streamlit !”)

Running the App:

Run the application using the command:

Streamlit run app.py

By default, Streamlit runs the application on port 8501

Script Rerun Model:

Streamlit follows a script rerun model. This means the entire Python script runs again whenever:

A user changes and saves the Python file.
A user interacts with a widget, such as a button, slider, or checkbox.

This allows the app to automatically update and display the latest results whenever the user makes a change.

Question 2: Write a Streamlit program that shows a page title, a header, a subheader,
normal text with st.write, a Markdown bullet list, a caption, a code block and a divider.
Explain the difference between st.write and st.markdown.

Answer:

The following Streamlit program demonstrates different text and formatting elements used to create a simple web page.

Program 

import streamlit as st

st.title(“My streamlit App”)
st.header(“Welcome to streamlit”)
st.subheader(“Introduction”)
st.write(“Streamlit is a python framework used to create interactive web apps.”)
st.markdown(“””
### Features of Streamlit : 
easy to use
Python-based framework
Interactive data visualization
“””)

st.caption(“This is a small caption.”)
st.code(“print(‘Hello, Streamlit)”, language=”python”)
st.divider()

Difference Between st.write() and st.markdown()

               st.write()						st.markdown()

Display text, numbers, dataframes and other objects.	Display text using Markdown formatting

Automatically handles different data types.			Supports headings, bold text, lists and links.

Useful for general output. 					Useful for formatted content.




Question 3: Create a student report card app using the dictionary below:

● student = {"name": "Asha Verma", "course": "Python", "marks": 82,
"previous_marks": 75}
● Show the name and course with st.write.
● Show the marks with st.metric and a delta equal to the change from the previous
marks.
● Show st.success for 90 and above, st.info for 75 to 89, st.warning for 50 to 74
and st.error below 50.
● Show the dictionary with st.json and say what the user sees for marks = 82.

Answer:

Import streamlit as st

# Student dictionary

student = {
	“name’: “Asha Verma”,
	“course”: “Python”,
	“marks’: 82,
	“previous_marks”: 75
}

# Display student name and course

st.write(“Student Name:”, student[“name”])
st.write(“Course:”, student[“course”])

# Display marks with delta

delta = student[“marks’] - student[“previous_marks”]

st.metric(
	label=”Student Marks”,
	value=student[“marks”],
	delta=delta
)

# Display result message based on marks

if student[“marks”] >= 90:
	st.success(“Excellent Performance”)
elif student [“marks”] >= 75:
	st.info(“Good Performance”)
elif student[“marks”] >= 50:
	st.warning(“Average Performance. Keep Improving”)
else:
	st.error(“Poor Performance. Needs Improvement”)

# Display complete dictionary in JSON format

st.subheader(“Student Report Card”)
st.json(student)


Question 4: Build a BMI calculator with st.text_input, two st.number_input widgets
(weight and height), st.selectbox and st.checkbox. When the Calculate button is
pressed, show the BMI and the category (Underweight, Normal, Overweight, Obese).
Explain why nothing appears before the button is pressed.

Answer:

Import streamlit as st

# App title

st.title(“BMI Calculator”)

# Text input for name

name = st.text_input(“Enter your Name:”)

# Number input for weight and height

weight = st.number_input(“Enter your weight (kg):”, min_value=1.0, max_value=300.0)
height = st.number_input(“Enter your Height (meters):”, min_value=0.5, max_value=2.5)

# Selectbox for gender

gender = st.selectbox(“Select Gender:”, [“Male”, “Female”, “other”])

# checkbox for confirmation

confirm = st.checkbox(“I confirm my details are correct”)

# Calculate button

if st.button(“Calculate BMI”):

	if name and confirm and height > 0:
		bmi = weight / (height ** 2)

		st.write(“Name:”, name)
		st.write(“Gender:”, gender)
		st.write(“Your BMI:”, round(bmi, 2))

		# BMI category
	
		if bmi < 18.5:
			st.warning(“Category: Underweight”)
		elif bmi < 25:
			st.success(“Category: Normal”)
		elif bmi < 30:
			st.info(“Category; Overweight”)
		else:
			st.error(‘Category: obese”)

	else:
		st.error(“Please enter your name and confirm your details.”)


# Why does nothing appear before the button is pressed?

Nothing appears because the BMI calculation and result display code are written inside the if st.button(“Calculate BMI”) condition.
Before clicking the button, this condition is False, so Streamlit does not execute the calculation or display the BMI result.


Question 5: Explain the layout tools of Streamlit: st.sidebar, st.columns, st.tabs,
st.expander and st.container. Then write a program that shows a sidebar slider to filter a
small DataFrame of cities by sales, three metrics in columns, a Table tab and a Chart
tab, and an expander with a description.

Answer:

1. Explanation of Streamlit layout Tools

st.sidebar: Displays widgets in a sidebar instead of the main page. It is useful for filter and user inputs.
st.columns:  Divides the page into multiple columns to display information side by side.
st.tabs:  Creates separate tabs to organize content into different sections.
st.expender:  Creates an expandable and collapsible section to show additional information.
st.container:  Groups multiple elements together in a single container.

2. Python Program

import stramlit as st
import pandas as pd

# App title

st.title(“City sales Dashboard”)

# Create DataFrame

data = {
“City”: [“Delhi”, “Mumbai”, “Meerut”, “Pune”, “Jaipur”],
	“Sales”: [50000, 80000, 30000, 60000, 40000]
}

df = pd.DataFrame(data)

# Sidebar slider

st.sidebar.header(“Filter Sales”)
min_sales = st.sidebar.slider(
	“Select Minimum Sales”,
	min_value=0,
	max_value=100000,
	value=30000
)

# Filter DataFrame

filtered_df = df[df[“Sales”] >= min_sales]

# Calculate metrics

total_sales = filtered_df[“Sales’].sum()
average_sales = filtered_df[“Sales”],mean()
total_cities = len(filtered_df)

# Display three metrics in columns

col1, col2, col3 = st.columns(3)

col1.metric(“Total Sales”, total_sales)
col2.metric(“Average sales”, round(average_sales, 2))
col3.metric(“Total cities”, total_cities)

# create tabs 

tab1, tab2 = st.tabs([“Table”, “Chart”])

# Table tab

with tab1:
	st.subheader(“City Sales Table”)
	st.dataframe(filtered_df)

# chart tab

with tab2:
	st.subheader(“City Sales Shart”)
	st.bar_chart(filtered_df.set_index(“city”))

# Expander

with st.expender(“Dashboard Description”):
	st.write(
		“This dashboard display city-wise sales data.”
		“Use the sidebar slider to filter cities based on minimum sales.
		“The metrics, table, and chart update according to the selected filter.”
)

# Container

with st.container():
	st.write(“This dashboard is created using Streamlit layout tools.”)


Question 6: Create a course registration page using st.form with text inputs, a
selectbox, a radio and a checkbox. After the form is submitted, validate the name (at
least 3 characters), the email (contains @ and a dot) and the terms. Show every error
with st.error, or a success message with st.balloons. Explain why a form is better than
separate widgets.

Answer:
import streamlit as st

st.title(“Course Registration Page”)

with st.form(“course_form”):

	name = st.text_input(“Enter Name”)
	email = st.text_input(“Enter Email”)

	course = st.selectionbox(
		“Select Course”,
		[“Python”, “Data Science”, “Machine Learning”]
	)

	mode = st.radio(“Learning Mode”, [“Online”, “offline”])

	terms = st.checkbox(“I accept the terms and conditions”)

	submit = st.form_submit_button(“Register”)

	if submit:
		if len(name.strip()) < 3:
			st.error(“Name must contain at least 3 characters.”)

		if “@” not in email or “.” not in email:
			st.error(“Please enter a valid email.”)

		if not terms: 
			st.error(“Please accept the terms and conditions.”)

		if (len(name.strip()) >=3 and
			“@” in email and “.” in email and terms):

			st.success(“Registration Successful”)
			st.balloons()


Why is a form better than separate widgets?

A form collects all information together.
It submits data using a single button.
It prevents the app from rerunning every time a user changes an input.
It makes the application more organized and user-friendly.

Question 7: What is st.session_state and why is it needed? Write a counter app with
Increase, Decrease (never below 0) and Reset buttons, and also show a plain Python
variable changed by the same buttons. Explain why the plain variable does not keep its
value and what the app shows after three clicks on Increase.

Answer:

What is st.session_state?

st.session_state is used in streamlit to store data between app reruns. It helps maintain values when a user interacts with widgets or buttons.

Python Program

import streamlit as st

# Initialize session state

if “count” not in st.session_state:
	st.session_state.count = 0

# Plain Python variable

normal_count = 0

st.title(“Counter App”)

st.title(“Counter App”)

st.write(“Session state Counter:”, st.session_state.count)
st.write(“Plain Python Counter:”, normal_count)

if st.button(“Increase”):
	St.session_state.count += 1
	normal_count += 1

if st.button(“Decrease”):
	st.session_state.count = max(0, st.session_state.count - 1)
	normal_count -= 1

if st.button(“Reset”):
	st.session_state.count = 0
	normal_count = 0

st.write(“Updated Session Counter:”, st.session_state.count)
st.write(“Updated Plain Variable:”, normal_count)


Why does the plain variable not keep its value?

A plain Python variable is reset whenever Streamlit reruns the script. But st.session_state preserves its value between reruns.

Output after three clicks on Increase

Session State Counter: 3
Plain Python Counter: 1

Question 8: Build a to-do list app that keeps its tasks in st.session_state:

● Add tasks with a text_input (with a key) and an on_click callback that also clears
the box.
● Show every task as a checkbox with a Delete button, each with a unique key.
● Delete a task using a callback with args.
● Show the line "X of Y tasks completed".
● Explain why widgets in a loop need unique keys.

Answer:

import streamlit as st

st.title(“To-Do List App”)

# Initialize tasks

if “tasks” not in st.session_state:
	st.session_state.tasks = [ ]

# Add task callback

def add_task():
	task = st.session_state.task_input
	if task.strip():
		st.session_state.tasks.append({
			“name”: task,
			“completed”: False
		})
	st.session_state.task_input = “”

# Delete task callback

def delete_task(index):
	st.session_state.tasks.pop(index)

# Text input and Add button

st.text_input(“Enter a task”, key=”task_layout”)

st.button(“Add Task”, on_click=add_task)

#Display tasks

completed = 0

for i, task in enumerate(st.session_state.tasks):

	col1, col2 = st.columns([3, 1])

	with col1:
		checked = st.checkbox(
		task[“Name”],
		value=task[“completed”],
		key=f”task_{i}”
	)

	with col2:
		st.button(
		“Delete”,
		key=f”delete_{i}”,
		on_click=delete_task,
		argos=(i,)
	)

	if task[“completed”]:
		completed += 1

# Completed tasks count

total = len(st.session_state.tasks)

st.write(f”{completed} of {total} tasks completed”)

Why do widgets in a loop need unique keys?

Widgets inside a loop need unique keys because Streamlit uses keys to identify individual widgets.
If multiple widgets have the same key, Streamlit may generate an error. Nique keys help Streamlit each widget separately.


Question 9: Create a CSV explorer data app:
● Upload a CSV with st.file_uploader and use a built-in sample DataFrame when
no file is uploaded.
● Read the file inside a function decorated with st.cache_data.
● Show the first rows, the shape and describe() of the data.
● Filter a text column with selectbox and multiselect, and show a bar chart of a
numeric column.
● Add st.download_button to download the filtered data as CSV. Explain the
difference between st.cache_data and st.cache_resource.

Answer:

import streamlit as st
Import pandas as pd

st.title(“CSV Explorer Data App”)

# Sample DataFrame

sample_data = pd.DataFrame({
	“Name”: [“Asha”, “Rahul”, “Sneha”, “Amit”, “Priya”],
	“City”: [“Delhi”, “Meerut”, “Delhi”, “Mumbai”, “Meerut”],
	“Sales”: [100, 200, 150, 300, 250]
})

# File uploader

uploader_file = st.file_uploader(“Upload csv File”, type=[“csv”])

# Cache data function

@st.cache_data
def load_data(file):
	return pd.read_csv(file)

# Load data

if uploaded_file is not None:
	df = load_data(uploaded_file)
else:
	df = sample_data

# Display data

st.subhader (“First Rows”)
st.dataframe(df.head())

st.subheader(“Data Shape”)
st.write(df.shape)

st.subheader(“Data Description”)
st.write(df.describe())

# Filter text column

text_column = st.selectbox(
	“Select Text Column”,
	df.select_dtypes(include=”object”).columns
)

values = st.multiselect(
	“Select Values”,
	df[text_column].unique()
)

filtered_df = df[df[text_column].isin(values)]

# Bar chart

numeric_column = st.selectbox(
	“Selecy Numeric Column”,
	df.selecy_dtypes(include=”number”).columns
)

st.bar_chart(filtered_df.set_index(text_column)[numeric_column])

# Download filtered data

csv = filtered_df.to_csv(index=False).encode(“utf-8”)

st.download_button(
	“Download Filtered CSV”,
	data=csv,
	file_name=”filtered_data.csv”,
	mime=”text/csv”
)

Difference between st.cache_data and st.cache_resource

st.cache_data					st.cache_resource

Cache data like DataFrame and CSV files.	Cache resources like database connections and ML model

Returns a copy of cached data.		Shares the same cached resource.

Used for data processing			Used for managing shared resources.


Question 10: Explain how to deploy a Streamlit app on Streamlit Community Cloud.
Write the project folder structure, the requirements.txt, the .gitignore, the line of code
that reads a secret with st.secrets, the secrets.toml file, the git commands that push the
project to GitHub and the steps to deploy. Why must secrets.toml never be committed?

Answer:

Streamlit Community Cloud is a free platform that allows us to deploy and share Streamlit Applications online directly from a GitHub repository.

1. Project Folder Structure

my_streamlit_app/

– app.py
– requirements.txt
– .gitignore
– .streamlit/
	– secrets.toml

2. Requirements.txt

This file contains the libraries required to run the application.

streamlit
pandas
numpy

3. .gitignore

This file prevents sensitive and unnecessary files from being uploaded to GitHub.

.streamlit/secrets.toml
__pycache__/
*.pyc
.env

4. Read a Secret Using st.secrets

In app.py , use:

import streamlit as st

api_key = st.secrets[“API_KEY”]

5. secrets.toml File

Create a folder named .streamlit and inside it create secrets.toml.

API_KEY = “your_secret_api_key”

6. Git Commands to Push the Project to GitHub

Open the terminal in the project folder and run:

git init
git add.
git commit -m “First commit”
git branch -m main
git remote add origin https://github.com/username/repository.git
git puch -u origin main

Replace username and repository with your GitHub username and repository name.

7. Steps to Deploy the App

Create a Github account and upload your project to a GitHub repository.
Visit Streamlit Community Cloud.
Sign in using your GitHub account.
Click on Create App.
Select your GitHub repository.
Select the branch(main).
Enter the main file path (app.py).
Open Advanced setting and paste the contents of secrets. Toml into the secrate section.
Click Deploy.
After deployment Streamlit provides a public URL to access and share your application.


Why must secrets.toml never be committed?

It contains sensitive information such as API keys, passwords and database credentials.
Uploading it to GitHub can expose private information to others.
It can lead to unauthorized access and security problems.
Therefore, it must be added to .gitignore and its contents should be entered securely in streamlit community cloud settings.



