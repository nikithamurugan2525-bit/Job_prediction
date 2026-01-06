file = "Job prediction.csv"

with open(file,"a") as file1 :
    if file1 :
        file1.write("name,coding_practice,communication,interviews,prediction")


def readiness(co_hrs,commu_lvl,int_atten):
    if co_hrs > 3 and commu_lvl > 75 and int_atten >= 4:
        return "Got placed"
    elif co_hrs >= 2 and commu_lvl >= 60:
        return  "At the selection state"
    else:
        return "Not selected"

name = input("Enter the name :")
coding_practice = int(input("Enter the coding practice time :"))
communication = int(input("Enter the communication level  : "))
interviews= int(input("Enter the number of interviews mocked  :"))


prediction = readiness(coding_practice,communication,interviews)

with open(file,"a") as file1 :
    file1.write(f"{name},{coding_practice},{communication},{interviews}\n")



print("\n_________________________________________")
print("\nData saved successfully")
print("\nThe prediction level :",prediction)

