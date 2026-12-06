# basechk4.py <bin> <lo> <hi> <step> : SH-4 LE (Naomi). score bases by RAM pointers (0x0C000000-0x0E000000) landing on prologues
import sys,struct
b=open(sys.argv[1],'rb').read(); lo,hi,st=(int(x,0) for x in sys.argv[2:5])
P=[v for (v,) in struct.iter_unpack('<I',b[:len(b)//4*4]) if 0x0C000000<=v<0x0E000000 and not v&1]
PRO=(b'\x22\x4f',b'\xe6\x2f',b'\xd6\x2f',b'\xc6\x2f',b'\x86\x2f')
r=[]
for base in range(lo,hi,st):
    h=sum(1 for v in P if 0<=v-base<len(b)-1 and b[v-base:v-base+2] in PRO); r.append((h,base))
r.sort(reverse=True); print('ptrs',len(P)); [print(' %08x %d'%(x,h)) for h,x in r[:6]]
