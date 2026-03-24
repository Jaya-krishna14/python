a=[[1,2],[5,7]]
b=[[5,7],[6,7]]
result=[[0,0],[0,0]]
for i in range(len(a)):
    for j in range(len(a[0])):
        for k in range(len(b)):
            result[i][j]+=a[i][k]*b[k][j]
for r in result:
 print(r)