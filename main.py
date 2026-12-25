import os
S=[b""]*97+[bytes([i])for i in range(97,123)]
T=bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n",b" "*27)
n=os.listdir("/input")[0]
d=open("/input/"+n,"rb").read()
o=b"".join(map(bytes.__mul__,map(S.__getitem__,d.translate(None,b"0123456789\n")),map(int,d.translate(T).split())))+b"\n"
open("/output/"+n[:-3]+".out","wb").write(o)
