# เบลอป้ายข้อมูล/ลายมือบนฟิล์ม L99.05 (กล่องพิกัดในภาพกว้าง 1100 px) · python3 parts/blur_l9905.py <โฟลเดอร์ที่มี l9905_p*.jpg>
import sys
from PIL import Image,ImageFilter
B={22:[(112,675,172,738)],   # ป้ายข้อมูลมุมซ้ายล่างฟิล์ม IVP
   24:[(858,728,928,814)]}   # ลายมือ/เลขบนมุมขวาล่างฟิล์ม RP
d=sys.argv[1]
for p,bs in B.items():
    fn=f'{d}/l9905_p{p}.jpg'; im=Image.open(fn); s=im.size[0]/1100
    for (x0,y0,x1,y1) in bs:
        b=(int(x0*s),int(y0*s),int(x1*s),int(y1*s))
        im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(radius=max(6,int(8*s)))),b)
    im.save(fn,quality=82)
print('ok')
