a=[[1,2,3],
   [4,5,6],
   [7,8,9]]
trace=0
for i in range(3):
    trace+=a[i][i]
    print("trace:",trace)