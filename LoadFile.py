import csv
#filedate= open('filename','mode')
'''
Operarions
read - filedate=open('filename','r')
write - filedata=open('filename','w')
append - filedata=open('filename','a')
create - filedata=open('filename','x')
'''

## reading the files
# d = open('sample.csv')
# print(d.read())
# # print(d.readline())
# # print(d.readlines())
# l1 = d.readlines()
# print(l1[3])
# d.close


## Create file
# f = open('Data2.csv', 'x') ## creating the file
f = open('Data2.csv', 'w') ## wrting the file
f.write('Name, Age, City\n')
f.write('John, 25, York\n')
f.close

## Auto close
with open('Data2.csv', 'w') as f:
    f.write('Name, Age, City\n')
    f.write('Ganesh, 31, Bangalore\n')
    f.write('Gir, 40, Chennai\n')

with open('Data2.csv', 'a') as f:
    f.write('Ganesh, 45, Goa\n')
    f.write('aish, 23, TN\n')


try:
    with open('Data2.csv', 'r') as f:
        print(f.readlines())
except FileNotFoundError:
    print("file not found")
