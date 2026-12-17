l,w,s=0,1,0
text=input("Text: ")
for i in range(len(text)):
    if text[i].isalpha():
        l += 1
    if text[i]==' ':
        w += 1
    if text[i]=='!' or text[i]=='.' or text[i]=='?':
        s += 1

L=(l/w)*100
S=(s/w)*100
index = round(0.0588*L-0.296*S-15.8)

#grade
if index<1:
    print("Before Grade 1\n")
elif index>=16:
    print("Grade 16+\n")
else:
    print("Grade",index)
