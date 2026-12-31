from oc721 import O,pm
O[0]['y']='เอนไซม์อื่นคู่กับสารตัวอื่น <b>transketolase คู่บีหนึ่ง lysyl hydroxylase คู่วิตามินซี ceruloplasmin คู่ทองแดง</b>'
O[3]['y']='ชักเฉพาะที่ต้องเริ่มข้างเดียว <b>สะดุ้งเป็นชุดไม่ใช่เกร็งกระตุกทั้งตัว</b> ส่วน Lennox-Gastaut มักเริ่มโตกว่านี้และเกร็งตอนหลับ'
if __name__=='__main__':pm.gen('/home/claude/ped.json','data_ped','PED72C_01','MDCU72|RoC|',O)
