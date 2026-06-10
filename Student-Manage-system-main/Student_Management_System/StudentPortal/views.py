from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.http import request
import pandas as pd
from django.conf import settings
import os

# Hardcoded login credentials (for demo purposes, NOT secure)
correct_username = "user123"
correct_password = "password123"
from django.shortcuts import redirect
from django.contrib import messages
import os

# Path to your Excel file
EXCEL_FILE_PATH = os.path.join(settings.BASE_DIR, 'StudentPortal', 'Data', 'Student_Data.xlsx')

def Login(request):
    if request.method == 'POST':
        # Get username and password from POST request
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check credentials
        if username == correct_username and password == correct_password:
            # Redirect to index.html if credentials are correct
            return redirect('index')  # 'index' is the name of the URL pattern for index page
        else:
            # Show an error message if credentials are invalid
            return render(request, 'StudentPortal/Login.html', {'error': 'Invalid username or password.'})
    
    return render(request, 'StudentPortal/Login.html')

def index(request):
    return render(request, 'StudentPortal/index.html')

def student_info_view(request):
        
    # Reading the Excel file
    df = pd.read_excel(EXCEL_FILE_PATH)
    
    # Normalize column headers by replacing spaces with underscores
    df.columns = [col.replace(' ', '_').replace("'", "") for col in df.columns]

    # Handling Null Values
    df.fillna('', inplace=True)

    # Convert the DataFrame to a list of dictionaries for easy template rendering
    students_data = df.to_dict(orient='records')

    # Get the registration number from the GET request
    reg_number = request.GET.get('Student_ID')
    
    if reg_number:
        # Filter student data based on the entered registration number
        filtered_students = [student for student in students_data if str(student.get('Student_ID')) == reg_number]
    else:
        filtered_students = []

    # Prepare context for rendering the template
    context = {
        'students': filtered_students  # Passing filtered students to the template
    }

    # Render the Student_info.html with the context
    return render(request, 'StudentPortal/Student_info.html', context)

# views.py
import pandas as pd
from django.shortcuts import render

def view_students(request):
    # Read the Excel file
    excel_file_path = 'StudentPortal/Data/Student_Data.xlsx'  
    df = pd.read_excel(excel_file_path)

    # Convert DataFrame to a list of dictionaries to pass to the template
    students = df.to_dict(orient='records')

    return render(request, 'StudentPortal/view_students.html', {'students': students})


def redirect_to_student_portal(request):
    return redirect('/StudentPortal/')

def data_entry_view(request):
    return render(request, 'StudentPortal/Data_entry.html')

def Student_report_view(request):
    return render(request, 'StudentPortal/Student_report.html')

def Student_operations_view(request):
    return render(request, 'StudentPortal/Student_operations.html')

def view_students_view(request):
    return render(request, 'StudentPortal/view_students.html')

from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.forms import AuthenticationForm

# def Login(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(request, data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             auth_login(request, user)
#             return redirect('index')  # Redirect to index page on successful login
#     else:
#         form = AuthenticationForm()
    
#     return render(request, 'StudentPortal/Login.html', {'form': form})


def save_student_details(request):
    if request.method == 'POST':
        print("received post")

        # Extract data from the form
        student_data = {
            'First Name': request.POST.get('First_Name', ''),
            'Middle Name': request.POST.get('Middle_Name', '').strip(),
            'Last Name': request.POST.get('Last_Name', '').strip(),
            'Student ID': request.POST.get('Student_ID', '').strip(),
            'Class': request.POST.get('Class', '').strip(),
            'Division': request.POST.get('Current_Division', '').strip(),
            'Fathers Name': request.POST.get('Fathers_Name', '').strip(),
            'Occupation of Father': request.POST.get('Occupation_of_Father', '').strip(),
            'Education of Father': request.POST.get('Education_of_Father', '').strip(),
            'Mothers Name': request.POST.get('Mothers_Name', '').strip(),
            'Occupation of Mother': request.POST.get('Occupation_of_Mother', '').strip(),
            'Education of Mother': request.POST.get('Education_of_Mother', '').strip(),
            'Phone': request.POST.get('Phone', '').strip(),
            'Email': request.POST.get('Email', '').strip(),
            'Address': request.POST.get('Address', '').strip(),
            'Location': request.POST.get('Location', '').strip(),
        }

        # Check if the Excel file exists
        if os.path.exists(EXCEL_FILE_PATH):
            # Load existing Excel file
            df = pd.read_excel(EXCEL_FILE_PATH)
        else:
            # If the file doesn't exist, create a new DataFrame with headers
            df = pd.DataFrame(columns=[
                'First Name', 'Middle Name', 'Last Name', 'Student ID', 'Class', 'Division',
                'Fathers Name', 'Occupation of Father', 'Education of Father',
                'Mothers Name', 'Occupation of Mother', 'Education of Mother',
                'Phone', 'Email', 'Address', 'Location'
            ])

        # Append the new student data to the DataFrame
        df = df.append(student_data, ignore_index=True)

        # Write the updated DataFrame back to the Excel file
        df.to_excel(EXCEL_FILE_PATH, index=False)

        # Success message
        messages.success(request, 'Student details saved successfully!')

        # Redirect to the form page
        return redirect('student-form')

    # If not POST, render the form page
    return render(request, 'StudentPortal')

#-------------------------------------------------------------------------------------------------------------
#view_students

# import pandas as pd
# from django.shortcuts import render

# def view_students(request):
#     # Load Excel data into a pandas DataFrame
#     excel_file_path = 'StudentPortal/Data/Student_Data.xlsx'  # Replace with the actual file path
#     df = pd.read_excel(excel_file_path, engine='openpyxl')

#     # Convert the DataFrame to a list of dictionaries for easy use in the template
#     data = df.to_dict(orient='records')

#     # Pass the data to the template
#     return render(request, 'StudentPortal/view_students/', {'data': data, 'columns': df.columns})

#-----------------------------------------------------------------------------------------------------------------

def student_operations(request):
    file_path = os.path.join(settings.BASE_DIR, 'StudentPortal', 'Data', 'Student_Data.xlsx')
    
    # Read the Excel file
    df = pd.read_excel(file_path)
    
    # Convert the dataframe to a dictionary for easier access in the template
    data = df.to_dict(orient='records')
    
    # Debug: Print data to the console
    print(data)
    
    return render(request, 'StudentPortal/Student_operations.html', {'students': data})


