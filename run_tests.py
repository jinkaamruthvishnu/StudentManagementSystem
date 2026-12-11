import urllib.request
import json
import sys

base = 'http://localhost:5000/api'

print("="*60)
print(" STUDENT MANAGEMENT SYSTEM - AUTOMATED INTEGRATION TESTER")
print("="*60)

try:
  # 1. Login
  req = urllib.request.Request(base+'/auth/login', data=json.dumps({'email':'admin@university.edu','password':'admin123'}).encode('utf-8'), headers={'Content-Type':'application/json'})
  res = urllib.request.urlopen(req)
  data = json.loads(res.read())
  token = data['data']['token']
  print("[SUCCESS] 1. Admin JWT Login Test: Passed")

  headers = {'Content-Type':'application/json','Authorization':f'Bearer {token}'}

  # 2. View Students
  req = urllib.request.Request(base+'/students', headers=headers)
  res = urllib.request.urlopen(req)
  students = json.loads(res.read())['data']
  print(f"[SUCCESS] 2. View Students Directory Test: Passed ({len(students)} records found)")

  # 3. Search Student
  req = urllib.request.Request(base+'/students?search=alex', headers=headers)
  res = urllib.request.urlopen(req)
  s_found = json.loads(res.read())['data']
  print(f"[SUCCESS] 3. Real-Time Search API Test: Passed ({len(s_found)} match found)")

  # 4. Add Student
  new_s = {'name':'Standalone Tester','rollNumber':'TEST-999','department':'Computer Science','year':'1st Year','email':'tester@university.edu','phone':'1234567890','gender':'Male','dob':'2005-01-01','address':'Test Street'}
  req = urllib.request.Request(base+'/students', data=json.dumps(new_s).encode('utf-8'), headers=headers)
  res = urllib.request.urlopen(req)
  added = json.loads(res.read())['data']
  s_id = added['_id']
  print("[SUCCESS] 4. Add Student API Test: Passed")

  # 5. Update Student
  upd = {'name':'Standalone Tester Updated','rollNumber':'TEST-999','department':'Computer Science','year':'1st Year','email':'tester@university.edu','phone':'1234567890','gender':'Male','dob':'2005-01-01','address':'Updated Address'}
  req = urllib.request.Request(base+f'/students/{s_id}', data=json.dumps(upd).encode('utf-8'), headers=headers, method='PUT')
  res = urllib.request.urlopen(req)
  print("[SUCCESS] 5. Update Student API Test: Passed")

  # 6. Attendance
  req = urllib.request.Request(base+'/attendance', data=json.dumps({'student':s_id,'status':'Present','date':'2026-06-28'}).encode('utf-8'), headers=headers)
  res = urllib.request.urlopen(req)
  print("[SUCCESS] 6. Attendance Module Test: Passed")

  # 7. Marks
  req = urllib.request.Request(base+'/marks', data=json.dumps({'student':s_id,'subject':'Algorithms','marksObtained':98,'totalMarks':100,'grade':'A+'}).encode('utf-8'), headers=headers)
  res = urllib.request.urlopen(req)
  print("[SUCCESS] 7. Marks Module Test: Passed")

  # 8. Delete Student
  req = urllib.request.Request(base+f'/students/{s_id}', headers=headers, method='DELETE')
  res = urllib.request.urlopen(req)
  print("[SUCCESS] 8. Delete Student API Test: Passed")

  print("="*60)
  print(" ALL 8 INTEGRATION TESTS PASSED 100% SUCCESSFULLY!")
  print("="*60)
except Exception as e:
  print(f"[ERROR] Test failed: {e}")
