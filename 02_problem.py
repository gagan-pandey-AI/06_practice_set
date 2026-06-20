marks1 = int(input("enter marks 1: "))
marks2 = int(input("enter marks 2: "))
marks3 = int(input("enter marks 3: "))


# check for total persentage 

total_persentage = (100)*(marks1 + marks2 + marks3)/300

if(total_persentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("You are passed ", total_persentage)
    
else:
    print("faild, try again next year", total_persentage)