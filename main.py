import glob,re
f=glob.glob('/input/*')[0]
open(f.replace('in','out'),'w').write(f"{sum(map(int,re.findall(r'took=(\d{1,30})ms',open(f).read())))}")