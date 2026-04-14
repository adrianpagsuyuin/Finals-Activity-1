#Adrian Pagsuyuin 
#Part 1: Identify & Create(Warm-up)
print("\nPart 1: Creation")

#A tuple of 5 favorite fruits
fruits = ("Banana", "Apple", "Mango", "Grapes", "Avocado")

#A list of 5 daily tasks
daily_tasks = ["Study", "Workout", "Code", "Eat", "Sleep"]

#A set of unique numbers 
unique_numbers = set([1, 2, 2, 3, 4, 4, 5])

#A dictionary with keys
student_info = {
    "name": "Adrian",
    "age": 19,
    "course": "BSIT"}

print("Fruits (Tuple):", fruits)
print("Daily Tasks (List):", daily_tasks)
print("Unique Numbers (Set):", unique_numbers)
print("Student Info (Dictionary):", student_info)

#Part 2: Manipulation Challenge
print("\nPart 2: Manipulation")

#List Tasks

#Add a new task
daily_tasks.append("Play Games")

#Remove one task
daily_tasks.remove("Eat")

#Sort the list
daily_tasks.sort()
print("\nUpdated List:", daily_tasks)

#Tuple Tasks
print("\nTuple Task:")
temp_list = list(fruits) #Unlocked (Convert to List)
temp_list[1] = "Blueberry"  #Modified (Change the value)
fruits = tuple(temp_list) #Locked (Convert back to Tuple)
print(fruits)
#Tulad sa Assignemnt 1, Dahil ang tuple ay immutable
#kailangan muna itong i-convert sa list (na mutable o pwedeng baguhin) gamit ang list() function
#Pagkatapos mabago ang value, ibinabalik natin ito sa tuple() para maging immutable o protected ulit ang data."

#Mag-eerror lang code kapag direktang baguhin ang value
#Ibig sabihin, kapag na-assign na ang mga values, hindi na ito pwedeng palitan, dagdagan, o burahin.
#fruits[0] = "Blueberry"

#Set Tasks

#Add a number
unique_numbers.add(6)

#Remove a number
unique_numbers.remove(1)

#Show how duplicates are removed
#Sa line, ang set() constructor ay automatic nag-aalis ng duplicates.
#Kaya ang [1, 2, 2, 3, 4, 4, 5] ay magiging {1, 2, 3, 4, 5}.
print("\nSet:", unique_numbers)

#Ito ang dalawang duplicate numbers na naremove
print("\nDuplicates that were removed:", 2, 4)

#Dictionary Tasks
#Add a new key "grade"
student_info["grade"] = 1.28

#Update "age"
student_info["age"] = 19
print("\nAll keys and values:", student_info.items())
