import sys
from PIL import Image
a=[Image.open(f'out/p-{int(i):02d}.png') for i in sys.argv[2:]]
w,h=a[0].size; s=Image.new('RGB',(w*2,h*((len(a)+1)//2)),'white')
for i,m in enumerate(a): s.paste(m,((i%2)*w,(i//2)*h))
s.save(sys.argv[1])
