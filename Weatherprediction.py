weather=(1,0,0,1,1,0,1)
sunny=0
rainny=0

for i in range (len(weather)):
    if weather[i]==0:
        rainny+=1
    else:
        sunny+1
if sunny>rainny:
    print("Good weather")
else:
    print("Bad weather")
    