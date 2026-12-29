import math
import statistics as stat
def validate_expense_count(n):
  try:
    n=int(n)
    if n>=0:
      return True
    else:
      return False
  except ValueError:
    return False
def get_expense():
  while True:
      n=input("Enter the number of expenses: ")
      if validate_expense_count(n)==True:
        n=int(n)
        return n
      else:
        print("Invalid Input")

def validate_amount(amount):
  try:  
    amount=float(amount)
    if amount > 0 and math.isfinite(amount):
        return True
    else:
        return False
  except ValueError:
        return False
def normalize_description(desc):
  desc=desc.strip()
  if desc=="":
    desc="No description"
  return desc
def add_expense():
 
   while True:
     amount=input("Enter the amount: ")
     if validate_amount(amount)==True:
       amount=float(amount)
       break
     else:
      print("Invalid Amount")

   while True:
    categ=input("Enter the category: ")
    categ=normalize_category(categ)
    if categ=="":
      print("Invalid Input.")
    else:
      break

   desc=input("Enter the Description: ")
   desc=normalize_description(desc)
   return amount,categ,desc
def display(amount,categ,desc):
    print(f"Amount: ₹{amount:.2f}")
    print(f"Category: {categ.capitalize()}")
    print(f"Description: {desc}")

def cal_total(total,amount):
   total=total+amount
   return total

def update_category_total(cat_totals, cat, a):
    if(cat in cat_totals):
      cat_totals[cat]=cat_totals[cat]+a
    else:
      cat_totals[cat]=a

def normalize_category(categ):
  categ=categ.strip().lower()
  return categ
def calculate_statistics(amounts):
  if len(amounts)==0:
    return None
  else :
    mean=stat.mean(amounts)
    median=stat.median(amounts)
    maximum=max(amounts)
    minimum=min(amounts)
    result=[mean,median,maximum,minimum]
    return(result)
def disp_summary(expenses,amounts,total,cat_totals):
 print(f"Total Expenditure: ₹{total:.2f}")
 print(f"Number of Expenses: {len(expenses)}")
 print(f"Unique Categories: {len(cat_totals)}")
 result=calculate_statistics(amounts)
 if result is not None:
  print(f"Average:₹{result[0]:.2f}")
  print(f"Median:₹{result[1]:.2f}")
  highest_amount=result[2]
  print(f"Maximum:₹{highest_amount:.2f}")
  lowest_amount=result[3]
  print(f"Minimum:₹{lowest_amount:.2f}")
 #Displaying the expense detail  
  print("--------Highest Expense---------\n")
  for j in expenses:
   if(j[0]==highest_amount):
    display(j[0],j[1],j[2])
  print("--------Lowest Expense---------\n")
  for j in expenses:
   if(j[0]==lowest_amount):
    display(j[0],j[1],j[2])
  print("--------Category_wise Expenditure---------\n")
  for cat,a in cat_totals.items():
   print(f"{cat.capitalize()}: ₹{a:.2f}({(a/total)*100:.2f}%)")
 else:
   print("No amount recorded")

def main():
 expenses=[]
 exp_count=get_expense()
 for i in range(exp_count):
  amount,categ,desc=add_expense()
  expense=[amount,categ,desc]
  expenses.append(expense)
 total=0 
 amounts=[]
 cat_totals={}
 for j in expenses:
    a,cat,des=j
    display(a,cat,des)
    amounts.append(a)
    total=cal_total(total,a)
    update_category_total(cat_totals, cat, a)

 
 disp_summary(expenses,amounts,total,cat_totals) 

if __name__ == "__main__":
   main()