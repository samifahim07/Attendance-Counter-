days = int(input("How many days> ?"))

present_day = 0

for i in range(days):
    status = int(input("Day" + str(i+1) + "(1 = Present, 0 = Absent)"))
    
    if status ==1:
        present_day = present_day+1
absent_days = days - present_day
total_present = (present_day/days)*100


print("\n--- Attendance Report ---")
print("Total Days:", days)
print("Present Days:", present_day)
print("Absent Days:", absent_days)
print("Attendance Percentage:", total_present, "%")