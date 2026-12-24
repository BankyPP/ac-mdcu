# ปิดทับชื่อคนในรูปเฉลย (รันซ้ำทุกครั้งหลังครอปรูปใหม่)
from PIL import Image,ImageDraw
for n,b in (('gs133_408_09',(288,294,394,317)),('gs133_401_07',(62,147,134,171)),('gs133_407_42',(645,358,800,382)),('gs133_406_03',(30,166,84,188))):
    p=f'si/img/{n}.jpg';i=Image.open(p);ImageDraw.Draw(i).rectangle(b,fill='#bbbbbb');i.save(p,quality=80)
