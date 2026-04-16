print("enter your marks")
math=int(input("math:"))
english=int(input("english:"))
science=int(input("science:"))
history=int(input("history:"))

sum=math+english+science+history
print("sum of all subjects=" ,sum)

perc = (sum/400)*100

print(end="percentage marks = ")
print(perc)