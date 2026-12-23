import os,re
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');f=os.listdir(i)[0]
n=sum(map(int,re.findall(rb'took=([0-9]{1,30})ms',open(os.path.join(i,f),'rb').read())))
open(os.path.join(o,f[:-3]+'.out'),'w').write(str(n))
