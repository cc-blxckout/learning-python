employee_count = 0

total_regular_pay = 0
total_overtime_pay = 0
total_payroll = 0

weekly_hours = 0
standard_hours = 40

while weekly_hours != -1:
    weekly_hours = float(input("Enter the employee's weekly hours: "))
    # Type "-1" in the weekly hours input to stop and calculate totals.
    if weekly_hours != -1:
        employee_count += 1
        hourly_rate = float(input("What is the employee's hourly rate? "))
        if weekly_hours > standard_hours:
            regular_hours = standard_hours
            regular_pay = standard_hours * hourly_rate
            total_regular_pay += regular_pay
            overtime_hours = weekly_hours - standard_hours
            overtime_pay = overtime_hours * (hourly_rate * 1.5)
            total_overtime_pay += overtime_pay
        else:
            regular_hours = weekly_hours
            regular_pay = weekly_hours * hourly_rate
            total_regular_pay += regular_pay

total_payroll = total_regular_pay + total_overtime_pay

print("\033[1m\nPAYROLL SUMMARY\033[0m")
print(f"Employees processed: {employee_count}")
print(f"Regular payroll: ${total_regular_pay:,.2f}")
print(f"Overtime payroll: ${total_overtime_pay:,.2f}")
print(f"\nTotal payroll: ${total_payroll:,.2f}")
