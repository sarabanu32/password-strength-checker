password=input("Enter your password: ")

length = len(password)

has_upper= any(c.isupper() for c in password)
has_lower= any(c.islower() for c in password)
has_number= any(c.isdigit() for c in password)
has_symbol= any(not c.isalnum() for c in password)

score= 0

if length >= 8:
  score += 1
if has_upper:
  score += 1
if has_lower:
  score +=
if has_number:
  score += 1
if has_symbol:
  score += 1

if score <=2:
  print("Weak password")
elif score == 3 or score ==4:
  print("Medium password")
else:
  print("Strong password")
  
