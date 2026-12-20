import glob,re
f,=glob.glob('/in*/*')
open('/output'+f[6:-2]+'out','w').write(str(sum(map(int,re.findall('took=(\d+)ms',open(f).read())))))
