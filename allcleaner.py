def clean_email(email):
    email = email.strip() .lower()
    if "@" in email and "." in email and email.count ("@")==1:
      return email
    else :
      return None
def clean_phone(phone):
    digits =""
    for ch in phone:
       if ch.isdigit() or ch=="+":
           digits= digits +ch
    if digits.startswith("+256") and len(digits)==13:
      return digits
    elif  digits. startswith("256") and len(digits)==12:
      return "+" + digits
    elif digits.startswith("0") and len(digits)==10:
      return "+256"+ digits[1:]
    else:
      return None
file = open("contacts.txt")
lines =file.readlines()
file.close()
out=open("clean_contacts.txt","w")
good=0
bad=0
for line in lines:
    parts =line.split(",")
    if len(parts) !=3:
      print("skipped:",line.strip())
      bad=bad+1
    else:
        name = parts[0].strip().title()
        email= clean_email(parts[1])
        phone= clean_phone(parts[2])

        if email is None or phone is None:
           print("problem with:",name)
           bad=bad+1
        else:
           out.write(name+","+email+","+phone+"\n")
           good=good+1
out.close()
print ("Good:",good,"Bad:",bad)
