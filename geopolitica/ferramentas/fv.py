import sys,glob
from PIL import Image
D=sys.argv[1];f=sorted(glob.glob(f'work/{D}/f*.jpg'),key=lambda p:float(p.split('/f')[-1][:-4]));n=10;o=Image.new('RGB',(n*216,-(-len(f)//n)*384))
for i,p in enumerate(f):o.paste(Image.open(p).resize((216,384)),(i%n*216,i//n*384))
o.save(f'work/{D}.jpg',quality=90)
