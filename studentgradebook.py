my_dict = {"David":99,"Ella":100,"Avi":69,"Auratuffsimga":67,"C.Messi":67}
sum=0
for score in my_dict.values():
    sum+=score
print(sum)
aver = sum/5
print(" average of five students",aver)
print("Maximun score by ",max(my_dict))
print(" minimum score by ",min(my_dict))