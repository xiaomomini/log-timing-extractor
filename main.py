import os,re
f,=os.listdir('/input')
print(sum(map(int,re.findall(r'took=(\d{1,30})ms',open('/input/'+f).read()))),file=open('/output/'+f[:-2]+'out','w'))
