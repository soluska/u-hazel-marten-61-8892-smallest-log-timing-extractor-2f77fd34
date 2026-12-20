import glob,re
f=glob.glob('/input/*')[0]
open(f.replace('in','out'),'w').write(f"{sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))}")