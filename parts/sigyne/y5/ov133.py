# (ro,num) → override {stem, opts, ans, why adj}. ช้อยตัวแรกที่มี * = คำตอบ · ที่ไม่ระบุ = ใช้ของไฟล์ M25
def o(s):
    L=[x.strip() for x in s.split('|')]; a=[i for i,x in enumerate(L) if x.startswith('*')]; assert len(a)==1,s
    return dict(opts=[x.lstrip('*') for x in L],ans=a[0])
def q(stem=None,opts=None):
    d={}
    if stem: d['stem']=stem
    if opts: d.update(o(opts))
    return d
OV={
('401','1'):q('A 19-year-old woman, Tanner stage 1, has primary amenorrhea. The progestin challenge test is negative and the estrogen–progestin challenge test is positive. What is the diagnosis?','*Kallmann syndrome|Turner syndrome|Delayed puberty|Ovarian failure|MRKH syndrome'),
('401','3'):q('A patient has a 10-week-size cystic mass on physical examination. Ultrasound shows a 10-cm uniloculated mass in the pelvic cavity. After the team has scrubbed in, the mass cannot be palpated. What should be done?','Continue the surgery|*Ultrasound in the operating room|Tell her relatives|Stop anesthesia and wait until she wakes up|Change to laparoscopy'),
('401','14'):q('A woman has had abdominal pain for 3 days, located at the suprapubic area. No mass is palpable. She also has frequent urination. What investigation is the most appropriate?','Hysteroscopy|*Urinalysis|Transvaginal ultrasound|CT abdomen|Wet smear'),
('401','17'):q('A picture shows a myoma lying under the endometrium and bulging into the uterine cavity (submucosal myoma). What is the most appropriate treatment?'),
('401','18'):q('A copper IUD was inserted, but its strings cannot be found. What should be done next?','*Ultrasound to locate the IUD|Insert another copper IUD|Diagnostic laparoscopy|Hysterectomy|Reassurance'),
('401','23'):q(None,'IB1, radical hysterectomy with node dissection|IB2, radical hysterectomy with node dissection|IB3, radical hysterectomy with node dissection|*IIIC1, concurrent chemoradiation|IIIC2, concurrent chemoradiation'),
('401','27'):q('Each month a woman has lower abdominal pain that alternates between sides, beginning about 2 weeks before her period. What is the diagnosis?'),
('401','28'):q('A woman leaks urine when she coughs, and she also feels a sudden urge to void immediately. What is the diagnosis?','SUI|UUI|*MUI|OAB|Overflow incontinence'),
('402','1'):q('A 25-year-old woman has a painless, irregular-border mass at the labia majora that has persisted for 2 weeks. What is the most likely diagnosis?','Behcet disease|*Condyloma acuminata|Primary syphilis|Bartholin abscess|Chancroid'),
('402','3'):q('A medical student scrubs in for removal of a dermoid cyst. When the cyst is opened, hair and nails are seen inside. The student wants to photograph it and send the picture to a class group for study. Which statement is correct?',"It can be photographed freely because it is for education|It can be photographed if the surgeon agrees|It can be photographed if the hospital director agrees|*The director's permission is not required, but the patient's written consent is|It can be photographed as long as her face is not shown"),
('402','7'):q('A girl with primary amenorrhea presents with a midline lower abdominal mass palpable one-third of the way above the pubic symphysis. What is the most likely diagnosis?'),
('402','11'):q('The picture shows the cervix and vagina of a woman with abnormal vaginal discharge. What is the diagnosis?'),
('402','14'):q(None,'Whiff test|Vaginal pH|*Lactobacilli|Wet smear|Inspection of the discharge'),
('402','16'):q('A woman with recurrent PID from Neisseria gonorrhoeae has right upper quadrant pain. What is the diagnosis?'),
('402','18'):q('A 32-year-old woman, P2A1, has had amenorrhea for 5 months. She had normal menses since she was 14. She had an abortion treated with uterine curettage. Pregnancy test, TSH and prolactin are normal. After a progesterone challenge test she had no bleeding. Which is the most suitable investigation?','Hysteroscopy|24-hour serum cortisol|Serum 17-OH progesterone level|Transvaginal ultrasound|*Estrogen–progesterone challenge test'),
('402','28'):q('Which statement about the conventional Pap smear is NOT correct?','The endocervix is sampled with a cytobrush|Lubricant should not be applied to the cervix|*The slide is fixed in 75% alcohol|The slide is fixed immediately to avoid air-drying|The ectocervix is sampled with an Ayre spatula'),
('402','31'):q('A woman is diagnosed with incomplete abortion and undergoes uterine curettage. Histology of the curettings shows only decidua. What is the most likely diagnosis?'),
('402','32'):q('A woman has progressive dysmenorrhea. Ultrasound shows a 7-cm endometriotic cyst. What should be done next?','DMPA|Combined oral contraceptives|Levonorgestrel IUD|TAH with BSO|*Cystectomy'),
('402','34'):q('A 40-year-old woman with a history of breast cancer is undergoing chemotherapy including tamoxifen. Later she complains of spotting on her underwear. Which is the most likely cause?','Atrophic endometrium|Chronic endometritis|Acute cystitis|Submucous myoma uteri|*Endometrial polyp'),
('403','3'):q('A 36-year-old woman has had abnormal uterine bleeding for 2 days. The final diagnosis is abortion and she needs curettage. Her insurance does not cover conditions caused by pregnancy, so she asks the doctor to write "thickened endometrium" on the medical certificate instead. What should the doctor do?',"Write that it was an abortion, for fear of losing the medical license|Write thickened endometrium, because a doctor must help the patient|*Do not write what is untrue, because it violates medical ethics|Refuse to fill in the insurance company's form|Contact the insurance agent so that the patient can discuss her policy rights"),
('403','10'):q('A cauliflower mass is found on the cervix, without extension to the vagina or elsewhere. What should be done next?','*Biopsy|Cytology|Co-testing|Colposcopy|Cold-knife conization'),
('404','3'):q('A woman has had labial ulcers on and off for 1 year; the latest ulcer appeared 7 days ago. Examination shows superficial lesions that have healed. Which drug is appropriate?','Benzathine penicillin G|*Acyclovir|Doxycycline|Metronidazole|Ceftriaxone'),
('404','4'):q('Vaginal discharge: pH 5.5, WBC 0–1, clue cells 0, whitish homogeneous, frothy 1+. What is the diagnosis?','Normal discharge|*Bacterial vaginosis|Candidiasis|Trichomoniasis|Gonorrhea'),
('404','7'):q('An asymptomatic woman comes for an annual check-up. Her cervix is shown in the picture. What is the best next management?'),
('404','11'):q('Vaginal discharge is gray and frothy 1+, with no parabasal cells. This is a manifestation of which organism?','*Gardnerella vaginalis|Trichomonas vaginalis|Candida albicans|Neisseria gonorrhoeae|Chlamydia trachomatis'),
('404','13'):q('What is the most common site of ureteral injury during abdominal hysterectomy?','Infundibulopelvic ligament|Interstitial portion of the ureter entering the trigone|*Level of the uterine artery|Vaginal angle|Medial leaf of the broad ligament'),
('404','15'):q('A 20-year-old woman has vulvar pruritus and profuse vaginal discharge. Wet preparation shows prominent WBCs, a few organisms with jerky movement and some clue cells. What is the diagnosis?','*Trichomoniasis|Bacterial vaginosis|Gonococcal infection|Chlamydial cervicitis|Vulvovaginal candidiasis'),
('404','16'):q('A 30-year-old woman has had a vulvar ulcer for 7 days. Examination shows old, small superficial ulcers on the vulva. They have come on and off for 1 year. What is the management?','No medication|Benzathine penicillin G|*Acyclovir|Metronidazole|Doxycycline'),
('404','18'):q("A woman whose LMP was 3 weeks ago has left lower quadrant pain. Fluid is found in the cul-de-sac. What is the most likely diagnosis?"),
('404','20'):q('Histology after uterine curettage shows an Arias-Stella reaction. The woman has left adnexal tenderness. What is the diagnosis?'),
('404','21'):q('A 15-year-old girl comes for HPV vaccination because she has had sexual intercourse. Her mother does not know and did not come with her. Should she be vaccinated?'),
('406','3'):q('A single woman had abdominal pain and vaginal bleeding; the doctor told her it was an abortion and treated her. Before discharge she asks for a medical certificate that does not mention abortion, because her colleagues think she is single. Which wording is LEAST appropriate?','Abnormal menstrual cycle|Abnormal vaginal bleeding|Abnormal uterine bleeding|Abnormal menstrual cycle with uterine and vaginal bleeding|*Ectopic pregnancy, as it actually was'),
('406','11'):q('A woman has had recurrent painful, dirty genital ulcers 6 times in 1 year. What is of LEAST concern?'),
('406','19'):q('A woman has had abdominal pain for 3 days, located at the suprapubic area. No mass is palpable. She also has frequent urination. What investigation is the most appropriate?','Hysteroscopy|*Urinalysis|Transvaginal ultrasound|CT abdomen|Wet smear'),
('406','24'):q('Cervical cytology screening shows LSIL. According to ASCCP 2019, what should be done next?','Reflex HPV testing|Co-testing at 1 year|Co-testing at 3 years|*Colposcopy|Reassurance'),
('406','25'):q('What is the most common genitourinary fistula?','Uterovesical fistula|Ureterovaginal fistula|Uterorectal fistula|*Vesicovaginal fistula|Rectovaginal fistula'),
('406','29'):q('Partner treatment is a must in all of the following EXCEPT:','Chlamydia|*Candidiasis|Gonorrhea|Syphilis|Trichomoniasis'),
('406','31'):q('What is the most common complication of a dermoid cyst?','*Torsion|Rupture|Infection|Malignant change|Degeneration'),
('407','2'):q('A 47-year-old multiparous woman is using a copper IUD. Pelvic examination shows an 8-week-size pregnant uterus, and the IUD strings are still visible. She wants to continue the pregnancy. What should be done first?','*TVS to exclude ectopic pregnancy|Leave the IUD in place and give antibiotics for 2 weeks|Leave the IUD in place and refer to the ANC clinic|Remove the IUD and refer to the ANC clinic|Remove the IUD and advise abortion'),
('407','14'):q('A woman has been infertile for 3 years. Which of the following cannot be used to assess ovarian reserve?','FSH|Clomiphene citrate challenge test (CCCT)|Anti-Müllerian hormone (AMH) test|*Inhibin, E2|Antral follicle count'),
('407','24'):q('A woman has abnormal vaginal discharge. Wet smear shows an organism with jerky movement and a few clue cells. What is the diagnosis?','BV|*TV|VVC|Gonorrhea|Atrophic vaginitis'),
('407','26'):q('A woman has a painful vaginal ulcer that has recurred on and off for 1 year. What is the appropriate treatment?','Metronidazole|*Acyclovir|Penicillin G|Ceftriaxone|Doxycycline'),
('408','4'):q('A 43-year-old woman has used DMPA for 3 years. For the past 5 months she has had spotting on her pad. What should be done?','Transvaginal ultrasound|*Endometrial biopsy|Reassurance; this is breakthrough bleeding|Oral progestin|Oral antibiotics'),
('408','10'):q('TVS shows bilateral cystic adnexal lesions with signs of bleeding inside the masses. What should be done?'),
('408','11'):q('Which adnexal finding on ultrasound is an indication for surgery?','Bilateral lesions|Size 5 cm|*Vascular flow on Doppler|Unilocular|Thin wall'),
('408','14'):q('A woman has pelvic pain and leaks urine when she sneezes. Post-void residual urine is 450 mL. What is the diagnosis?','SUI|UUI|Mixed incontinence|*Urinary retention|Overactive bladder'),
('408','15'):q('A woman who has recently given birth is obese and has fatty liver. Which contraceptive method is most appropriate?','*Copper IUD|Implant|COC|POP|LNG-IUS'),
('408','20'):q(None,'*Laparoscopy|Expectant management|Dilatation and curettage|Follow-up in 48 hours|Methotrexate'),
('408','26'):q('A patient has papules on the palms; before this there was a painless genital sore. Which test is NOT useful?'),
('408','27'):q('For which condition, once found, must the sexual partner be treated immediately?','Vulvovaginal candidiasis|*Gonorrhea|Late syphilis|Condyloma acuminata|Bacterial vaginosis'),
('408','28'):q('Red spots are seen on the cervix, with slight discharge. What is the diagnosis?'),
}
NEW={
('402','30'):dict(stem='A woman has adnexal tenderness. Ultrasound shows a small amount of fluid in the cul-de-sac and an adnexal cyst with mixed hypo- and hyperechoic echoes. What is the most likely diagnosis?',tag=['Pelvic pain & endometriosis','Ovary'],**o('PID|*Ruptured (hemorrhagic) corpus luteum cyst|Ectopic pregnancy|Ruptured endometriotic cyst|Twisted dermoid cyst'),nt='M25 ไม่มีข้อนี้ · โจทย์จดไว้แค่ tenderness adnexal, U/S few fluid in cul de sac with hypo hyper echnogenicity ไม่มีช้อยส์ → แต่งช้อยส์จากรายชื่อโรคที่ key 402 เขียน (PID, ruptured cyst, ectopic pregnancy, endometriosis) + เติม 1 ข้อ'),
('406','32'):dict(stem='A 50-year-old woman has postmenopausal bleeding. She has no underlying disease and takes no medication. Her last check-up was normal. What is the standard management?',tag=['Uterus & endometrium','Menopause','Onco'],**o('TVS|Pap smear|HSG|Reassurance|*Fractional curettage'),nt='M25 ไม่มีข้อนี้ · โจทย์และช้อยส์ครบใน M01 · key 406 วง fractional curettage (เขียน endometrial biopsy, CA endo)'),
}
