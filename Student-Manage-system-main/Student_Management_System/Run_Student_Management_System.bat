@echo off
cd D:\Projects\Student_Management_System\Student_Management_System
start "" "http://127.0.0.1:8000/StudentPortal"
python manage.py runserver
