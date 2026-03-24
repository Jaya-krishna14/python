n=int(input())
f=1
s=1
i=2
print(s)
print(f)
while i<=n:
    t=f+s
    print(t)
    f=s
    s=t
    i=i+1