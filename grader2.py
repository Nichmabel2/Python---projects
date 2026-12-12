
def grade (mark):
    if mark >= 90:
      return "excellent"
    elif mark >= 75:
      return  "distinction"
    elif mark >= 50:
      return   "pass"
    else:
      return   "fail"
for  i in range (3):
     name = input ("Student name:")
     try:
        mark = int( input("mark:"))
        print (name, "->" , mark, grade(mark))
     except ValueError:
        print ("Invalid mark, skipping",name)
