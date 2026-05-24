import re
def check_password(password):
    remark = []
    strength = 0
    if len(password) >= 8:
        strength += 1
    else:
        remark.append("Password should be at least 8 characters long.")
    if re.search(r"[A-Z]",password):
        strength += 1
    else:
        remark.append("Password should contain at least one uppercase letter.")
    if re.search(r"[a-z]",password):
        strength += 1   
    else:
        remark.append("Password should contain at least one lowercase letter.")
    if re.search(r"[0-9]",password):
        strength += 1
    else:       
        remark.append("Password should contain at least one digit.")
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]",password):
        strength += 1
    else:
        remark.append("Password should contain at least one special character.")
    if strength == 5:
        return "Strong Password", remark
    elif strength >= 3:     
        return "Moderate Password", remark
    else:
        return "Weak Password", remark
    

password = input("Enter a password to check: ")
result , remark =check_password(password)
print(result)
if remark:
    print("Remarks:")
    for r in remark:
        print("- " + r)