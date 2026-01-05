#Inputs we need from the user 
#Total rent 
# Total food ordered for snacking 
#Electricity per unit 
#Charge per unit
#Persons living in the room 
#Output 
#Total amount you have pay is 


rent=int(input("Enter your hostel rent = "))
food=int(input("Enter the amount of food ordered = "))
electricity_bill=int(input("Enter the total of electricity spend = "))
charge_per_unit=int(input("Enter the charge per unit = "))
persons=int(input("Enter the number of persons living in the hostel room = "))

total_bill= electricity_bill* charge_per_unit
output=(food+rent+total_bill)//persons
print("Each person will pay = ", output)