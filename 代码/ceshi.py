from re import*
file1='D:/NPL/mark.txt'
file2='D:/NPL/shai2.txt'
file1_object=open(file1,'r')
file2_object=open(file2,'r')
i=[]
n=[]
key=[]
lines=-1
data=[]
for line in file1_object:
    lis=split(compile('\t'),line)
    i.append(lis[0])
    n.append(lis[1])
    key.append(split('-',lis[3]))
    lines=lines+1
for line in file2_object:
    data.append(line)
print(i[5])
print(data[(int(i[5])-1)])
print(key[5][0],key[5][-1].strip())
            
                
