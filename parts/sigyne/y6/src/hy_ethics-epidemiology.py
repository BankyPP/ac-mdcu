import sys
sys.path.insert(0,"parts/sigyne/y6")
from hylib import groups,out
GR=groups("Ethics & epidemiology"); USED=set()
def G(*n):
    USED.update(n); r=[]
    for i in n:
        for k in GR[i]:
            if k not in r: r.append(k)
    return r
def S(id,title,trend,asked,pattern,pearls,m):
    d=dict(id=id,title=title,asked=asked,pattern=pattern,pearls=pearls,members=m)
    if trend: d['trend']=trend
    return d
rot=lambda ks:len({'|'.join(k.split('|')[:2]) for k in ks})
grp=[]
def group(t,*ss):
    ss=sorted(ss,key=lambda s:-rot(s['members'])); grp.append(dict(title=t,sections=ss))

group("ความลับผู้ป่วยและใบรับรองแพทย์",
S("certificate-wording","ผู้ป่วยไม่อยากให้เขียนว่าแท้ง / ติดเชื้อทางเพศ","ใบรับรองต้องผ่านสองด่าน: ไม่เท็จ และไม่เปิดเผยเกินจำเป็น",
["ขูดมดลูกจาก incomplete abortion ขอใบรับรองไม่ให้ระบุแท้ง คำใด LEAST appropriate → abnormal menstrual cycle","โจทย์คล้ายกันแต่ช้อยมี “ectopic pregnancy, as it actually was” (จริง ๆ เป็น abortion) → เลือก ectopic เป็น LEAST","ควรเขียนใบรับรองว่าอย่างไร → abnormal vaginal bleeding","Gonococcal urethritis หายแล้ว เขียนโรคอะไร → urinary tract (urethral) inflammation"],
["<b>ด่านที่ 1 ห้ามเท็จ</b>: ประมวลกฎหมายอาญา มาตรา 269 (แพทย์ทำคำรับรองเท็จ)","<b>ด่านที่ 2 ห้ามเปิดเผยเกินที่ผู้ป่วยยินยอม</b>: พ.ร.บ.สุขภาพแห่งชาติ 2550 มาตรา 7","ทางออก = <b>คำกว้างที่เป็นจริง</b>: อาการ (abnormal vaginal bleeding), อวัยวะที่อักเสบ (urethral inflammation), ได้รับหัตถการ ควรพักกี่วัน","คำที่ผิด: โรคที่ไม่ได้เป็น (vaginitis, ectopic, ความผิดปกติของรอบระดู)","เวชระเบียนยังต้องบันทึกการวินิจฉัยจริงครบถ้วน"],
["<b>Abnormal menstrual cycle</b> = LEAST appropriate เพราะไม่จริง (SI127, SI128, SI132) แต่ SI133 มีช้อย <b>ectopic</b> ที่ทั้งเท็จและเปิดเผยการตั้งครรภ์ → เลือก ectopic ก่อน","ถามว่า “เขียนอย่างไรดี”: vaginal bleeding ดีกว่า uterine bleeding เพราะเป็นอาการล้วน ส่วน AUB มีความหมายเฉพาะว่าไม่ตั้งครรภ์"],
G(7,27,35,42)),
S("colleague-asks","เพื่อนร่วมงาน / เพื่อนมาเยี่ยม ถาม นศพ. ว่าเป็นโรคอะไร","เคส ruptured ectopic + ลงทะเบียนว่าโสด ออกซ้ำแทบคำต่อคำ",
["Ectopic pregnancy ลงทะเบียนว่าโสด เพื่อนร่วมงานถาม นศพ. → เป็นนักศึกษา ให้ถามผู้ป่วยเอง","ผ่าตัด ruptured tubal pregnancy บอกว่าไม่เคยมีเพศสัมพันธ์ → อธิบายว่าให้การวินิจฉัยไม่ได้ ให้ถามผู้ป่วย","ช้อยไม่มี “ถามผู้ป่วย” → ask the surgeon; do not point her to the nurse"],
["<b>เจ้าของข้อมูล = ผู้ป่วย</b> → ปฏิเสธสุภาพ บอกเหตุผลสั้น ๆ ให้ถามผู้ป่วยเอง แล้วแจ้งผู้ป่วยว่ามีคนมาถาม","พ.ร.บ.สุขภาพแห่งชาติ 2550 มาตรา 7 + ประมวลกฎหมายอาญา <b>มาตรา 323</b> (ครอบคลุมผู้รับการศึกษาอบรมด้วย)","ห้าม: บอกโรคจริง, แต่งโรคปลอม, บอกใบ้, ให้อ่านเวชระเบียน, เดินหนีเฉย ๆ","คำว่า ectopic เผยเรื่องตั้งครรภ์ทันที จึงกระทบมากกว่าโรคทั่วไป"],
["ลำดับเลือกช้อย: <b>ถามผู้ป่วยเอง &gt; ถามแพทย์ผู้ผ่าตัด</b>; ข้อ SI134 ตอบ surgeon เพราะไม่มีช้อยถามผู้ป่วย (แพทย์ก็บอกไม่ได้ถ้าผู้ป่วยไม่ยินยอม)","ช้อยโยนไป resident / surgeon ดูถ่อมตัวแต่พลาดประเด็น: ไม่ใช่ใครมีตำแหน่งพอ แต่ใครเป็นเจ้าของข้อมูล"],
G(16,23,30,40)),
S("insurance-certificate","ขอให้แก้การวินิจฉัยเพื่อเบิกประกัน → ปฏิเสธ","",
["Ectopic / abortion ขอให้เขียน AUB หรือ thickened endometrium เพื่อเบิกประกัน → refuse and explain that it would be unethical","ช้อย “write abortion, for fear of losing license” ก็ผิด เพราะเหตุผลผิด"],
["<b>ปฏิเสธ + อธิบายเหตุผล</b> (ไม่ใช่ปฏิเสธเฉย ๆ) และเสนอสิ่งที่ทำได้ เช่น เขียนตามจริงเท่าที่ขอ แนะนำให้ถามสิทธิ์กับบริษัทเอง","เขียนเท็จ = ผิดจรรยาบรรณ + อาญา มาตรา 269 + ร่วมฉ้อประกัน","Autonomy ให้สิทธิ<b>เลือกไม่เปิดเผย</b> แต่ไม่ให้สิทธิสั่งแพทย์เขียนเท็จ","ห้ามโทรหาบริษัทประกันเอง = ละเมิดความลับ"],
["ต่างจากเคสขอปกปิดกับที่ทำงาน: ปกปิดด้วยคำกว้างที่จริง = ทำได้ · เปลี่ยนโรคเพื่อเงิน = ทำไม่ได้","ข้อจริยธรรมตรวจสองชั้น: <b>การกระทำถูกไหม และเหตุผลถูกไหม</b>"],
G(8,33,39)),
S("specimen-photo","ถ่ายรูปชิ้นเนื้อส่ง LINE / กลุ่มเรียน","",
["ถ่ายรูปก้อนเนื้อติดป้ายชื่อผู้ป่วยส่งเพื่อนทาง LINE → ทำได้เฉพาะเมื่อผู้ป่วยยินยอมเป็นลายลักษณ์อักษร","Dermoid cyst เห็นผมและเล็บ อยากส่งกลุ่มเรียน → ไม่ต้องขอผู้อำนวยการ แต่ต้องมี patient's written consent"],
["ผู้อนุญาต = <b>ผู้ป่วยเท่านั้น</b> เป็นลายลักษณ์อักษร; surgeon / director อนุญาตแทนไม่ได้","ข้อมูลสุขภาพ = ข้อมูลอ่อนไหวตาม <b>PDPA</b> ต้องยินยอมโดยชัดแจ้ง + พ.ร.บ.สุขภาพแห่งชาติ มาตรา 7","ได้ consent แล้วยังต้องปิดชื่อ, HN, สิ่งระบุตัว และส่งในช่องทางปลอดภัย"],
["ข้ออ้าง “เพื่อการศึกษา” หรือ “ไม่เห็นหน้า” ไม่พอ"],
G(6,32,41)))

group("Consent, autonomy และสิทธิผู้ป่วย",
S("preop-consent","สิ่งที่ต้องบอกก่อนผ่าตัด (ข้อที่สำคัญน้อยสุด)","คำตอบเดิมทุกครั้ง",
["Which is NOT part of essential pre-operative counseling and consent → cost of treatment","LEAST important information ตอนขอ consent → cost of the operation"],
["<b>ต้องบอก</b>: diagnosis · operative method / approach · อวัยวะที่จะเอาออก · ประโยชน์ · complications · ทางเลือกอื่นรวมถึงไม่ผ่า","นรีเวชเพิ่ม: ผลต่อการมีบุตร ฮอร์โมน เพศสัมพันธ์","<b>Consent สมบูรณ์ 4 องค์ประกอบ</b>: มีความสามารถตัดสินใจ · ได้ข้อมูล · เข้าใจ · สมัครใจ"],
["ค่าใช้จ่ายควรคุยในชีวิตจริง แต่ไม่ใช่แกนของ informed consent จึงเป็นคำตอบเสมอ"],
G(5,10)),
S("hpv-minor","วัยรุ่น 15–16 ปีขอ HPV vaccine โดยผู้ปกครองไม่รู้","คำตอบกลับด้านตามรุ่นของข้อสอบ",
["15 ปี มีเพศสัมพันธ์แล้ว แม่ไม่รู้ → vaccinate according to her rights + อธิบายว่าไม่รักษาเชื้อที่ติดแล้ว","15 ปี เข้าใจข้อมูล ขอให้เก็บความลับ (Thai clinical setting) → vaccinate based on patient rights","16 ปี (SI128, SI129) → do not vaccinate now; not an emergency, parental consent required"],
["<b>พ.ร.บ.การป้องกันและแก้ไขปัญหาการตั้งครรภ์ในวัยรุ่น พ.ศ. 2559</b>: อายุเกิน 10 แต่ไม่ถึง 20 ปี ตัดสินใจเอง ได้ข้อมูล บริการอนามัยการเจริญพันธุ์ และความลับ","ต้อง counselling: วัคซีน<b>กันการติดเชื้อใหม่ ไม่รักษาเชื้อเดิม</b>; มีเพศสัมพันธ์แล้วยังได้ประโยชน์เพราะมักยังไม่ติดครบทุกสายพันธุ์","ยังต้อง cervical screening ตามอายุ และแนะนำถุงยาง / คุมกำเนิด","ไม่เปิดเผยเรื่องเพศสัมพันธ์ให้แม่โดยพลการทุกกรณี"],
["<b>คลังขัดกันตามรุ่น</b>: ข้อเก่า SI128–129 ยึดผู้เยาว์ &lt; 18 ปี + ไม่เร่งด่วน = ต้องผู้ปกครองยินยอม; ข้อใหม่ SI132–134 ยึดสิทธิตาม พ.ร.บ. 2559 = ฉีดได้ → ยึดแบบใหม่ ถ้ามีช้อย <b>rights + อธิบาย</b>","ช้อย “autonomy alone / without counseling” ผิดเพราะขาดการให้ข้อมูล"],
G(15,28,34,38)),
S("autonomy","Autonomy: ปฏิเสธเลือด, living will, ขอยุติการตั้งครรภ์","ถามว่าเข้ากับหลักจริยธรรมข้อใด",
["Submucous myoma Hct 22% ปฏิเสธเลือดเพราะศาสนา → autonomy","ขอยุติการตั้งครรภ์ในอายุครรภ์ที่ถูกกฎหมาย รพ.ทำได้แต่ปฏิเสธ → ละเมิด autonomy มากที่สุด","70 ปี metastatic cancer มี living will ไม่ CPR ตอนนี้หมดสติ → no CPR, respecting autonomy"],
["<b>Autonomy</b> = เคารพการตัดสินใจของผู้มี capacity ที่ได้ข้อมูลครบ แม้แพทย์ไม่เห็นด้วย (พ.ร.บ.สุขภาพแห่งชาติ มาตรา 8) → บันทึก informed refusal + เสนอทางเลือกแทนเลือด","<b>Living will</b>: พ.ร.บ.สุขภาพแห่งชาติ 2550 <b>มาตรา 12</b> มีผลแม้หมดสติ ญาติลบล้างไม่ได้ แพทย์ที่ทำตามไม่มีความผิด","<b>ยุติการตั้งครรภ์ (อาญา แก้ไข 2564)</b>: ≤ 12 สัปดาห์ตามความประสงค์ · &gt; 12 ถึง 20 สัปดาห์หลังรับคำปรึกษา; แพทย์ไม่ทำเองได้แต่<b>ต้องส่งต่อ</b>","Beneficence = ทำประโยชน์ · Non-maleficence = ไม่ทำอันตราย · Justice = เป็นธรรม / จัดสรร · Fidelity = รักษาคำมั่น"],
["Hct ต่ำล่อให้ตอบ beneficence — คีย์เวิร์ด “respecting her decision” = autonomy","“หาที่ทำไม่ได้” ล่อให้ตอบ justice — ต้นเรื่องคือคำขอที่ถูกกฎหมายถูกปฏิเสธ","No CPR มีสองช้อย: เลือกเหตุผล autonomy ไม่ใช่ “โรครักษาไม่หาย”"],
G(36,37,43)),
S("student-exam","ผู้ป่วยไม่ยอมให้ นศพ. ตรวจ","",
["รอผ่าตัด labia majora ปฏิเสธเพราะหมอตรวจแล้ว 2 คน → ask the resident to change to another case","Vulvar hematoma ปฏิเสธการตรวจ → respect her refusal and observe with the doctor at the time of surgery"],
["<b>ผู้ป่วยมีสิทธิปฏิเสธการร่วมการเรียนการสอน</b>โดยไม่กระทบการรักษา","ยอมรับ ขอบคุณ แจ้ง resident / เปลี่ยนเคส","ตรวจภายใต้การดมยาเพื่อการเรียน<b>ต้องมี consent ชัดเจน</b>","ห้าม: ตรวจโดยไม่บอก, อ้างว่าเป็นโรงเรียนแพทย์, ให้ของแลก, ลอกผลตรวจคนอื่นมาเป็นของตน"],
["สองช้อยเรื่อง OR ไม่เหมือนกัน: นักศึกษา<b>แอบตรวจเอง</b>หลังดมยา = ผิด · <b>ร่วมดู</b>ขณะแพทย์ตรวจตามข้อบ่งชี้โดยผู้ป่วยรับรู้ = ยอมรับได้"],
G(24,31)),
S("hpv-9y","แม่ขอฉีด HPV vaccine ให้ลูก 9 ปี","",
["แม่ยืนยันให้ลูกสาว 9 ปีฉีด → อธิบายเด็กว่าควรฉีดก่อนมีเพศสัมพันธ์ แล้วฉีดโดยเด็ก assent"],
["เด็ก: <b>parental consent + child assent</b> ยึด best interest","วัคซีนได้ผลดีที่สุด<b>ก่อน sexual debut</b>; อายุ 9–14 ปีภูมิขึ้นดี","อธิบายตามวัย ไม่ต้องลงรายละเอียดเรื่องเพศ"],
["ช้อย “ยังมีเวลา รอก่อน” ดูเคารพเด็ก แต่ไม่ได้ประโยชน์ เพราะขอ assent ได้วันนี้","“Parent's right alone” ผิดเพราะข้ามเด็ก"],
G(14)),
S("disclosure-after-surgery","แจ้งผลหลังผ่าตัดที่เจอโรคไม่ตรงคาด","",
["ผ่าเพราะสงสัย appendicitis แต่เจอ ruptured corpus luteum cyst → บอกว่าซีสต์แตกทำให้ปวด ตัดรังไข่บางส่วน และ<b>ไม่ได้ตัดไส้ติ่ง</b>"],
["บอกครบ 3 ช่อง: <b>โรคจริงคืออะไร · ทำอะไรไป · ไม่ได้ทำอะไร</b>","ไส้ติ่งยังอยู่สำคัญมาก เพราะมีแผลหน้าท้องขวา แพทย์คนต่อไปอาจเข้าใจผิด","บันทึกในเวชระเบียนและใบสรุปให้ตรงกัน"],
["ช้อยที่จริงทุกคำแต่ไม่ครบ = ยังไม่ถูก เลือกช้อยที่ครบที่สุด"],
G(25)),
S("unnecessary-ct","สั่ง CT ติดตาม functional cyst โดยไม่จำเป็น","",
["30 ปี simple cyst คลินิกให้ CT whole abdomen จ่ายเอง → disagree with CT; TVS is sufficient"],
["Simple thin-walled cyst วัยเจริญพันธุ์ → มักยุบเองใน 6–8 สัปดาห์ เสี่ยงมะเร็งต่ำมาก","<b>TVS = ภาพหลักของ adnexal mass</b> ไม่มีรังสี ถูกกว่า; CT ไว้ดู metastasis เมื่อสงสัยมะเร็ง","หลักจริยธรรม: ไม่สั่งตรวจเกินจำเป็น (non-maleficence, justice)"],
["Cyst หายแล้วไม่ได้แปลว่าไม่ต้องติดตาม — ตัดสินจากข้อมูล ณ วันที่สั่งตรวจ"],
G(26)),
S("pv-exam","สิ่งที่ไม่ควรทำขณะตรวจภายใน","",
["Which should NOT be done during PV → lubricate the speculum with an antiseptic solution"],
["หล่อลื่น speculum ด้วย<b>น้ำอุ่น</b> หรือ water-based gel ปริมาณน้อย","น้ำยาฆ่าเชื้อ → Pap แปลผลยาก, culture / wet mount ลบลวง, ระคายเยื่อบุ","ควรทำ: อธิบายทุกขั้น ขออนุญาต มีผู้ช่วยอยู่ด้วย ปัสสาวะก่อน สังเกตสีหน้า"],
["ช้อยเรื่องมองหน้า / ถามว่าจะหลับตาไหม ฟังแปลกแต่ทำได้"],
G(22)))

group("Sexual assault",
S("semen-evidence","Acid phosphatase อยู่ได้นานเท่าไร","ตัวเลขเดียวที่ถามซ้ำ",
["หลัง sexual assault ตรวจพบ acid phosphatase ใน vaginal fluid ได้นาน → 72 hours"],
["<b>Acid phosphatase</b> จากต่อมลูกหมาก: สูงสุด 12 ชม.แรก ลดเร็วใน 24–48 ชม. พบได้ถึงราว <b>72 ชม.</b>","บวกได้แม้ผู้ก่อเหตุทำหมันหรือไม่มี sperm","เป็นแค่ <b>presumptive</b> → ยืนยันด้วย sperm, PSA (p30), DNA","ผลลบไม่ตัดการถูกล่วงละเมิด"],
["อย่าสับกับ motile sperm ซึ่งพบได้เป็นหลักชั่วโมง","เกิน 72 ชม. ยังต้องตรวจและดูแล ไม่ใช่เหตุปฏิเสธ"],
G(2)),
S("rape-care","ดูแลครั้งแรก: ป้องกันตั้งครรภ์ STI HIV","",
["NOT proper management ภายใน 72 ชม. → expectant management without prophylaxis","Direct consequence ที่ต้องจัดการใน first visit → risk of unintended pregnancy"],
["ทำพร้อมกัน 4 ด้าน: <b>บาดเจ็บ / จิตใจ · ตั้งครรภ์ · STI / HIV · หลักฐาน (โดยยินยอม)</b>","UPT แล้วให้ <b>EC</b>: LNG 1.5 mg ≤ 72 ชม., ulipristal 30 mg หรือ Cu-IUD ≤ 5 วัน; เสี่ยงตั้งครรภ์ราว 5% ต่อครั้ง","<b>HIV PEP ≤ 72 ชม. × 28 วัน</b>","STI (CDC 2021): ceftriaxone 500 mg IM ครั้งเดียว + doxycycline 100 mg bid 7 วัน + metronidazole 500 mg bid 7 วัน; HBV / HPV vaccine ตามประวัติ","นัดติดตามผลเลือดและสภาพจิตใจ"],
["ไม่ต้องรอผลตรวจหรือแจ้งความก่อนจึงรักษา"],
G(29,46)),
S("forced-finding","ผลตรวจร่างกายที่สนับสนุนการถูกบังคับ","",
["Physical finding most strongly supports forced intercourse → tear of the posterior fornix (ตัวลวง sperm in vagina, torn hymen, perineal tear, old hymenal notch)"],
["<b>แผลฉีกลึกที่ posterior fornix / fourchette = มีแรงกระแทก</b>","Sperm = มีการร่วมเพศ ไม่บอกว่าไม่ยินยอม","Hymen / perineal tear พบได้จากเพศสัมพันธ์โดยสมัครใจหรือคลอดบุตร; notch เก่าไม่จำเพาะ","ผู้เสียหายจำนวนมาก<b>ไม่มีบาดแผล</b> → ตรวจปกติไม่ปฏิเสธการข่มขืน"],
["Sperm ดูหนักแน่นแต่พิสูจน์คนละเรื่อง — โจทย์ถามคำว่า forced"],
G(12)),
S("rape-history","ประวัติที่สำคัญน้อยสุดทางการแพทย์","",
["Rape history: LEAST important medically → exact place where the assault occurred"],
["<b>ต้องถาม</b>: เวลาเกิดเหตุ ช่องทางล่วงล้ำ การหลั่ง ถุงยาง · อาบน้ำ / สวนล้าง / เปลี่ยนเสื้อผ้า · LMP และการคุมกำเนิด · เพศสัมพันธ์โดยสมัครใจครั้งล่าสุด · บาดแผล","เป้าหมาย 3 อย่าง: รักษาบาดเจ็บ · ป้องกันตั้งครรภ์ / STI / HIV · แปลผลหลักฐาน","สถานที่เกิดเหตุ = งานสอบสวนของตำรวจ"],
["Last consensual intercourse ดูก้าวก่าย แต่จำเป็นต่อการแปลผล sperm / DNA"],
G(13)),
S("rape-trauma-syndrome","Rape trauma syndrome และผลระยะยาว","แยกด้วยเวลา",
["Acute (disorganization) phase → feelings of fear and anger","Long-term consequence → orgasmic and other sexual dysfunction"],
["<b>Acute / disorganization (ชั่วโมง–สัปดาห์)</b>: ช็อก กลัว โกรธ อับอาย รู้สึกผิด นอนไม่หลับ ปวดเมื่อย; บางคนนิ่งเฉย","<b>Reorganization (เดือน–ปี)</b>: ฝันร้าย flashback phobia ย้ายที่อยู่ เลี่ยงเพศสัมพันธ์ vaginismus anorgasmia","ระยะยาวอื่น: PTSD, depression, chronic pelvic pain, ใช้สารเสพติด","ไม่ทำให้เกิด PCOS, endometriosis, POI, myoma"],
["ทุกช้อยพบได้จริง → ตัดด้วย<b>ระยะเวลา</b>: ปัญหาทางเพศทั้งหมดเป็นระยะหลัง"],
G(21,45)),
S("rape-facts","ข้อเท็จจริงเรื่องการข่มขืน","",
["Which statement about rape is true → most rapes are committed by someone the victim knows"],
["ผู้ก่อเหตุเป็น<b>คนรู้จักราว 8 ใน 10</b> (ข้อมูลสหรัฐฯ)","แรงจูงใจหลัก = <b>power, anger, control</b> ไม่ใช่ sexual desire","แจ้งความเท็จพบน้อย ราว 2–10%","เกิดได้กับทุกคน ไม่ขึ้นกับการแต่งตัวหรือชื่อเสียง"],
["แพทย์มีหน้าที่รับฟังโดยไม่ตัดสินและไม่ใช่ผู้ชี้ว่าข่มขืนจริงหรือไม่"],
G(19)))

group("Sexual response & sexual dysfunction",
S("sexual-response","Masters–Johnson: sex flush, refractory period","",
["Sex flush คืออะไร → erythema over the chest and breasts during arousal","ชายต่างจากหญิงที่ phase ใดที่สุด → refractory period","ข้อใด FALSE → women have a long refractory period after orgasm","Most sensitive area of male external genitalia → frenulum"],
["ลำดับ: <b>excitement → plateau → orgasm → resolution</b>; แกนคือ vasocongestion + myotonia","<b>Sex flush</b>: ผื่นแดงเริ่มลิ้นปี่ → เต้านม / หน้าอก ปลาย excitement ถึง plateau จางหลัง orgasm","<b>Sex skin</b>: labia minora สีเข้มขึ้นจากเลือดคั่ง","<b>Refractory period มีในชาย</b> (นาทีถึงวัน นานขึ้นตามอายุ); หญิงกลับสู่ plateau ได้ → multiple orgasms","<b>Frenulum</b> ไวที่สุด (dorsal nerve of penis ← pudendal S2–4)"],
["Flush = หน้าอก · Skin = labia minora","ช้อย “corona of the glans <b>only</b>” ผิดเพราะคำว่า only"],
G(3,9,20,44)),
S("dysfunction-cause","ภาวะใดไม่ทำให้ sexual dysfunction","",
["LEAST likely to cause sexual dysfunction → asthma (ตัวลวง HT and its drugs, menopause, pregnancy, DM)"],
["ต้องมี: หลอดเลือด + เส้นประสาท + ฮอร์โมน + จิตใจ","<b>DM</b> ทำลายเส้นประสาทและหลอดเลือด · <b>HT</b> + beta-blocker / thiazide · <b>Menopause</b> ช่องคลอดแห้ง เจ็บ · <b>Pregnancy</b> ความต้องการเปลี่ยน","ยาที่พบบ่อย: SSRI, antihypertensives, antipsychotics","Asthma ไม่มีกลไกตรง → คำตอบ"],
["อย่าเลือก pregnancy เพราะ “ไม่ใช่โรค” — โจทย์ถามว่ามีผลต่อเพศสัมพันธ์ไหม"],
G(1)),
S("most-common-fsd","Sexual dysfunction ที่พบบ่อยสุดในหญิง","",
["Most common sexual dysfunction in women → low sexual desire (hypoactive sexual desire)"],
["ลำดับ (PRESIDE 2008): <b>low desire ราว 39% &gt; low arousal 26% &gt; orgasm 21%</b>","นับเฉพาะที่ทุกข์ใจร่วม เหลือราว 10% สำหรับ desire","เป็นโรคต้อง <b>≥ 6 เดือน + distress</b>; DSM-5 รวม desire กับ arousal เป็น female sexual interest / arousal disorder"],
["รุ่นพี่บางชุดตอบ anorgasmia — ใช้เฉพาะเมื่อช้อย<b>ไม่มี</b> low desire"],
G(4)),
S("vaginismus","Vaginismus: สาเหตุ","",
["NOT a cause of vaginismus → short vagina (ตัวลวง fear of pain, rape trauma, psychogenic, forced intercourse)"],
["Pelvic floor (levator ani, bulbospongiosus) <b>หดเกร็งโดยไม่ตั้งใจ</b>เมื่อมีการสอดใส่","วงจร: เจ็บ / ถูกทำร้าย → กลัว → เกร็ง → เจ็บซ้ำ","DSM-5: รวมกับ dyspareunia = genito-pelvic pain / penetration disorder","รักษา: ให้ความรู้, pelvic floor physiotherapy, vaginal dilator ไล่ขนาด, CBT / sex therapy"],
["ช่องคลอดสั้นทำให้ <b>dyspareunia</b> ได้ แต่ไม่ใช่สาเหตุของการเกร็ง"],
G(11)),
S("fsd-treatment","รักษา arousal / desire dysfunction","",
["Arousal dysfunction (“frigidity”) รักษาเหมาะสุด → couple counseling","Androgen therapy ข้อใดถูก → some studies support its efficacy for low sexual desire"],
["<b>เริ่มที่ประเมินสาเหตุ + couple / sex therapy</b> (sensate focus)","แก้สาเหตุร่วม: ซึมเศร้า, SSRI, ความเจ็บ, ช่องคลอดแห้ง (lubricant / vaginal estrogen)","<b>Transdermal testosterone</b>: ได้ผลปานกลางใน postmenopausal HSDD ขนาดเท่าระดับก่อนหมดระดู","ข้อมูลส่วนใหญ่ไม่เกิน 24 เดือน → <b>ความปลอดภัยและผลระยะยาวยังไม่ยืนยัน</b>"],
["ช้อยที่มี “all women”, “gold standard”, “long-term established” = ผิด"],
G(17,18)))

grp.sort(key=lambda g:-rot([k for s in g['sections'] for k in s['members']]))
assert USED==set(GR),set(GR)-USED
INTRO="<ul><li>สี่ก้อน: <b>ความลับ / ใบรับรองแพทย์</b>, <b>consent และสิทธิผู้ป่วย</b>, <b>sexual assault</b> และ <b>sexual response / dysfunction</b></li><li>ข้อ ethics เป็นเคสไทยเดิมวนซ้ำ: เพื่อนถามโรคของผู้ป่วย ectopic, ใบรับรองหลังแท้ง, เบิกประกัน, ถ่ายรูปชิ้นเนื้อ, วัยรุ่นขอ HPV vaccine, consent ก่อนผ่าตัด (cost = คำตอบ)</li><li>หลักตอบ: <b>ไม่เขียนเท็จ + ไม่เปิดเผยความลับ + ให้ผู้ป่วยตัดสินใจหลังได้ข้อมูล</b>; ช้อยที่ทำถูกแต่เหตุผลผิดก็ผิด</li><li>กฎหมายที่ใช้ซ้ำ: พ.ร.บ.สุขภาพแห่งชาติ 2550 มาตรา 7 (ความลับ), 8 (ปฏิเสธการรักษา), 12 (living will) · อาญา มาตรา 269 (รับรองเท็จ), 323 (เปิดเผยความลับ) · PDPA · พ.ร.บ.ตั้งครรภ์วัยรุ่น 2559</li><li>ข้อเรื่องเพศและ sexual assault เป็นความจำสั้น ๆ พบมากในรุ่น SI124–126: acid phosphatase 72 ชม., sex flush, refractory period, low desire, asthma</li></ul>"
for g in grp:
    print(rot([k for s in g['sections'] for k in s['members']]),g['title'],[(s['id'],len(s['members']),rot(s['members'])) for s in g['sections']])
out("ethics-epidemiology",dict(tag="Ethics & epidemiology",title="Ethics & epidemiology",intro=INTRO,groups=grp))
