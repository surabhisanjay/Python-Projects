l = [8,18,27,36,45,54,63,72]
final_num=[]
for i in range(81):
    final_num .append(i)

print(len(final_num))
final =[]
for i in l:
    if i!=8 :
        row=[]
        for j in range(i,i+9):
            print(i)
            row.append(final_num[j])
        final.append(row)
    else:
        row=[]
        for j in range(0,9):
            row.append(final_num[j])
        final.append(row)
print(final)

