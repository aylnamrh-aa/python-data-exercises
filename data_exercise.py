#1

def check_number(number):
    if  number>0:
        print("Positive number")
    elif number<0:

        print("Negative number")
    else:
        print("Zero")

num=int(input())
check_number(num)


#2

def sum_numbers(numbers):
    total=0
    for i in numbers:
        total+=i
    print(total)
numbers = [10, 25, 5, 40]
sum_numbers(numbers)

#3
def clean_name(name):
    name=name.strip().lower().title()
    print(name)

name = "   nİgAR   mƏmmƏdOvA  "
clean_name(name)

#4
def safe_divide(a, b):
    
    try:
        return a/b
        
    except :
        print("Do not divide by zero")
    

a=int(input())
b=int(input())
print(safe_divide(a,b))


#5
def get_price(products, product_name):
    
     if product_name not in products:
        print("Product not found")
     else:
         print(products[product_name])
        





products = {
    "GPS": 120,
    "Sensor": 50,
    "Camera": 200
}
(get_price(products, "DVR"))

#6
def get_item(items, index):
    try:
        return items[index]
    except:
        print("There is no item at this index")



items = ["GPS", "Sensor", "Camera"]
index=int(input())
(get_item(items,index))

#7
def convert_to_int(value):
    try:
        value=int(value)
        return value
    except:
        print("An invalid value has been entered")

value = "2026"
print(convert_to_int(value))


#8
def check_client_status(client):
    
     if client["is_blocked"]==True:
        print(f"{client["name"]} blocked")
         
     if client["balance"]<0:
         print(f"{client["name"]} in debt")
     elif client["balance"]==0:
         print(f"{client["name"]} not in debt")
     else:
         print(f"{client["name"]} has overpaid")

client = {
    "name": "Bravo",
    "balance": -250,
    "is_blocked": False
}
(check_client_status(client))

#9
def get_long_words(words):
    new_list=[]
    for i in words:
        if len(i)>5:
            new_list.append(i)
    print(new_list)

words = ["if", "function", "try", "dictionary", "set", "python"]
get_long_words(words)


#10
def calculate_total(basket):
    total=0
    for i in basket:
        total+=(i["price"]*i["count"])
    print(total)
        
        


basket = [
    {"name": "GPS", "price": 100, "count": 2},
    {"name": "Sensor", "price": 50, "count": 3},
    {"name": "Camera", "price": 200, "count": 1}
]
calculate_total(basket)


#11
def get_best_students(results):
    the_highest_score=0
    for i in results:
        if i[1]>the_highest_score:
            the_highest_score=i[1]
    print(the_highest_score)
    telebeler=[]
    for i in results:
        if i[1]==the_highest_score:
         telebeler.append(i[0])
    print(telebeler)


results = [
    ("Ali", 75),
    ("Nigar", 96),
    ("Murad", 88),
    ("Leyla", 96)
]
get_best_students(results)


#12
def analyze_attendance(registered, attended):
  registered_attended=[]
  registered_absent=[]
  unregistered_attended=[]
  for i in registered:
      if i in attended:
          registered_attended.append(i)
      else:
          registered_absent.append(i)
  print(registered_attended)
  print(registered_absent)
  for i in attended:
      if i not in registered:
          unregistered_attended.append(i)
  print(unregistered_attended)
registered = {"Ali", "Nigar", "Murad", "Leyla", "Samir"}
attended = {"Ali", "Leyla", "Samir", "Tural"}
analyze_attendance(registered,attended)

#13

def detect_file_type(filename):
    if filename.endswith(".xlsx")==True:
        print("Excel file")
    elif filename.endswith(".docx")==True:
        print("Word file")
    elif filename.endswith(".pdf")==True:
        print("Pdf file")
    elif filename.endswith(".png")==True or filename.endswith(".jpg")==True:
        print("Image file")
    else:
        print("Unknown file type")

(detect_file_type("report.xlsx"))

#14
def check_pin(correct_pin, entered_pins):
 i=0
 while i<len(entered_pins):
     if entered_pins[i]==correct_pin:
         print(f"{i+1}th attempt: login successful")
         return
     i+=1
     
 print("Login blocked")
     

     



correct_pin = "1234"
entered_pins = ["1111", "2222", "1234", "9999"]
check_pin(correct_pin, entered_pins)

#15
def process_order(order):
    try:
        print("Customer:", order["customer"])
    except KeyError:
        print("Information is incomplete")
        
    try:
        order["price"]=int(order["price"])  
        order["count"]=int(order["count"])
        print ("Total amount=", order["price"]*order["count"], "AZN")
    except ValueError:
        print("Price or quantity is not a valid number")

    if order["paid"]==True:
        print("Status:paid")
    else:
        print("Status:not paid")





order = {
    "customer": "Araz",
    "price": "150",
    "count": "3",
    "paid": True
}
process_order(order)

#16
numbers = [4, 8, 15, 16, 23, 42]
even = []
odd = []
big_numbers = []

for i in numbers:
    if i%2==0:
        even.append(i)

    else:
        odd.append(i)
    if i>20:
            big_numbers.append(i)
print(even)
print(odd)
print(big_numbers)







#18

stock = {
    "GPS": 10,
    "Sensor": 5,
    "Camera": 3
}

sales = {
    "GPS": 4,
    "Sensor": 2,
    "Camera": 5
}
remaining_stock={}

for i in stock:
     remaining_stock[i]=stock[i]-sales[i]
     if sales[i]>stock[i]:
          remaining_stock[i]=0
     

print(remaining_stock)


#19

names = ["Ali", "Nigar", "Murad", "Leyla"]
scores = [85, 92, 67, 74]
dict={}

for i in range (len(names)):
     dict[names[i]]=scores[i]

print(dict)


#20

clients = [
    {"name": "Araz", "balance": 0},
    {"name": "Bravo", "balance": -200},
    {"name": "Kontakt", "balance": 350},
    {"name": "Optimal", "balance": -50}
]
for i in clients:
     if i["balance"]<0:
          i["status"]="in debt"
     elif i["balance"]>0:
          i["status"]="overpaid"
     else:
          i["status"]="balanced"
print(clients)


#21
number = 2468
hasil=1
while number>0:
    hasil= hasil* (number%10)
    number= number//10
print(hasil)



#22
files = [
    "report.xlsx",
    "contract.docx",
    "photo.png",
    "invoice.pdf",
    "table.xlsx",
    "scan.pdf"
]
excel_files = []
word_files = []
pdf_files = []
other_files = []

for i in files:
     if i[i.index("."):]==".pdf":
          pdf_files.append(i)
     elif i[i.index("."):]==".xlsx":
          excel_files.append(i)
     elif i[i.index("."):]==".docx":
          word_files.append(i)
     else:
          other_files.append(i)

print(excel_files)
print(word_files)
print(pdf_files)
print(other_files)


#23
results = [
    ("Ali", 75),
    ("Nigar", 96),
    ("Murad", 88),
    ("Leyla", 96)
]
students=[]
the_highest_score=0

for i in results:
     if i[1]>the_highest_score:
          the_highest_score=i[1]
for i in results:
     if i[1]==the_highest_score:
          students.append(i[0])

print(students)
print(the_highest_score)


#24
registered = {"Ali", "Nigar", "Murad", "Leyla", "Samir"}
attended = {"Ali", "Leyla", "Samir", "Tural"}
registered=list(registered)
attended=list(attended)

Registered_attended= []
Registered_absent= []
Unregistered_attended= []

for i in registered:
     if i in attended:
          Registered_attended.append(i)
     else:
          Registered_absent.append(i)
for i in attended:
     if i not in registered:
          Unregistered_attended.append(i)

Registered_attended=set(Registered_attended)
Registered_absent=set(Registered_absent)
Unregistered_attended=set(Unregistered_attended)
print(Registered_attended)
print(Registered_absent)
print(Unregistered_attended)


#25
orders = [
    {"id": "ORD-001", "customer": "Araz", "amount": 250, "status": "paid"},
    {"id": "ORD-002", "customer": "Bravo", "amount": 500, "status": "unpaid"},
    {"id": "ORD-003", "customer": "Kontakt", "amount": 150, "status": "paid"},
    {"id": "ORD-004", "customer": "Optimal", "amount": 0, "status": "cancelled"},
    {"id": "ORD-005", "customer": "Irshad", "amount": 700, "status": "paid"}
]
paid_orders = []
unpaid_orders = []
cancelled_orders = []
paid_total = 0
largest_paid_customer = ""
max_paid=0

for i in orders:
     if i["status"]=="paid":
          paid_orders.append(i["customer"])
     elif i["status"]=="unpaid":
          unpaid_orders.append(i["customer"])
     else:
          cancelled_orders.append(i["customer"])

     paid_total+=i["amount"]
     if i["amount"]>max_paid:
          max_paid=i["amount"]
          largest_paid_customer=i["customer"]

print(paid_orders)
print(unpaid_orders)
print(cancelled_orders)
print(paid_total)
print(largest_paid_customer)


