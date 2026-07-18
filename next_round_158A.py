n,k=map(int,input().split())
scores=list(map(int,input().split()))
advanced=0
target=scores[k-1]
for score in scores:
    if score>=target and score>0:
        advanced +=1

print(advanced)