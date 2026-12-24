# เบลอชื่อ/ข้อมูลผู้ป่วยบนฟิล์ม L99.08 (กล่องพิกัดในภาพกว้าง 1100 px) · python3 parts/blur_l9908.py <โฟลเดอร์ที่มี l9908_p*.jpg> · แม่แบบสำหรับบทใหม่
import sys,json
from PIL import Image,ImageFilter
# boxes in 1100-px coords
B={8:[(645,396,745,414),(835,396,1000,414),(645,598,745,616),(566,700,600,800)],
   10:[(860,118,1000,190),(780,765,945,790)],
   15:[(497,160,600,220),(805,160,905,220)],
   19:[(500,228,1072,262)],
   25:[(553,138,660,170),(785,138,915,168),(548,430,660,475),(785,420,915,472)]}
d=sys.argv[1]
for p,bs in B.items():
    fn=f'{d}/l9908_p{p}.jpg'; im=Image.open(fn); s=im.size[0]/1100
    for (x0,y0,x1,y1) in bs:
        b=(int(x0*s),int(y0*s),int(x1*s),int(y1*s))
        reg=im.crop(b).filter(ImageFilter.GaussianBlur(radius=max(6,int(8*s))))
        im.paste(reg,b)
    im.save(fn,quality=82)
print('ok')
