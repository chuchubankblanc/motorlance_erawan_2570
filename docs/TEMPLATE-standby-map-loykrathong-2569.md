# Template: แผนที่จุด standby รถพยาบาลประจำงาน (ต้นแบบจากงานลอยกระทง 2569)

> ศูนย์เอราวัณ สำนักการแพทย์ กรุงเทพมหานคร
> โค้ดล่าสุดของแท็บ "ลอยกระทง 24 พ.ย." จาก repo `motorlance_erawan_2570` (commit `9976ac7`)
> ลิงก์ใช้งานจริง: https://chuchubankblanc.github.io/motorlance_erawan_2570/loy2569/

> **หมายเหตุ (ธ.ค. 2569):** แท็บงานพิเศษเปลี่ยนไปอ่านข้อมูลจาก Google Sheet แล้ว งานใหม่ไม่ต้องแก้โค้ดตามเอกสารนี้ ให้ใช้ [ADMIN-GUIDE.md](ADMIN-GUIDE.md) แทน เอกสารนี้เก็บไว้เป็นบันทึกโค้ดฉบับงานลอยกระทง 2569

เอกสารนี้รวบรวม**เฉพาะโค้ดส่วนแผนที่รถพยาบาลประจำงานลอยกระทง** เพื่อนำไปใช้เป็นต้นแบบของงานอื่น ๆ เช่น สงกรานต์ เคาท์ดาวน์ ปีใหม่ หรืองานพระราชพิธี

---

## 1. ภาพรวม

| ส่วน | หน้าที่ |
|---|---|
| **ข้อมูล** (`LOY`, `HYDRO`) | รายชื่อจุด พิกัด และเบอร์โทร **งานใหม่แก้แค่ส่วนนี้เป็นหลัก** |
| **HTML** | หัวข้อ (hero), ปุ่มกรอง (chips), กล่องแผนที่, แถบรายการด้านข้าง |
| **CSS** | ธีมสีงานกลางคืน ไอคอนหมุด การ์ดรายการ และการรองรับมือถือ |
| **JS** | วาดหมุด เส้นแม่น้ำ ป๊อปอัป รายการ ตัวกรองตามประเภท และการซูม |
| **หน้าแชร์** (`assemble.py`) | สร้างลิงก์แยกที่มีหัวข้อและภาพตัวอย่างของงานเอง สำหรับ LINE และ Facebook |

**ประเภทหน่วยที่รองรับ** (แต่ละประเภทมีสี ไอคอน ปุ่มกรอง และหัวข้อรายการของตัวเอง)

| key | ความหมาย | สี | ไอคอน |
|---|---|---|---|
| `amb` | รถพยาบาล standby ศูนย์เอราวัณ | แดง `#e23d4b` | รถพยาบาล |
| `als` | รถ ALS ของโรงพยาบาล ประจำจุดงาน | ม่วง `#6d4fd8` | รถพยาบาลสีม่วง |
| `mtl` | ทีม Motorlance (1 ทีมมีได้หลายจุด) | ส้ม `#f08a12` | มอเตอร์ไซค์ |
| `hydro` | HYDROLANCE เรือ ดูแลช่วงแม่น้ำระหว่างสะพาน | ฟ้า/เขียวน้ำทะเล | เรือ + เส้นแม่น้ำ |

**ต้องใช้ร่วมกับ**
- Leaflet 1.9.4 (`vendor/leaflet.js` และ `vendor/leaflet.css`)
- ขอบเขต 50 เขตของ กทม. ใน `window.MTL_DATA.districts` (GeoJSON จาก `source/data.js`)
- ฟอนต์ Sao Chingcha (`--font-display`) และ IBM Plex Sans Thai (`--font-body`)
- ตัวแปรสีกลางของเว็บ: `--surface`, `--ink`, `--muted`, `--line`, `--calm`, `--signal`
- ภาพดาวเทียม Esri World Imagery และแผนที่ถนน OpenStreetMap (ไม่ต้องใช้ API key)

---

## 2. ขั้นตอนทำงานใหม่จาก template นี้ (checklist)

1. **ข้อมูล:** แก้ `LOY.amb`, `LOY.als`, `LOY.mtl` และ `HYDRO.zones` (ดูหัวข้อ 3) ประเภทไหนไม่ใช้ ให้ใส่เป็น `[]`
2. **ข้อความ:** แก้ชื่อแท็บ, `eyebrow` (วันที่งาน) และ `loy-title` ใน HTML (หัวข้อ 4)
3. **ตัวเลขบนปุ่มกรอง:** ไม่ต้องแก้เอง สคริปต์นับจากข้อมูลให้ ยกเว้นตัวเลข HYDROLANCE `<b>2</b>` ที่เขียนไว้ตายตัว
4. **ปุ่มซูม:** ปรับกรอบ `loyOld` (เกาะรัตนโกสินทร์) หรือเปลี่ยนเป็นโซนหลักของงานใหม่
5. **ธีมสี:** เปลี่ยนค่า `--loy-night`, `--loy-dusk`, `--loy-river`, `--loy-moon`, `--loy-lotus` ให้เข้ากับงาน หรือลบดวงจันทร์และกระทงใน hero ออก
6. **หน้าแชร์:** แก้ `LOY_TITLE`, `LOY_DESC`, slug ของลิงก์ (เช่น `songkran2570`) และภาพ `og.jpg` ขนาด 1200×630 ใน `assemble.py` (หัวข้อ 7)
7. **Build:** ข้อมูลงานอยู่ใน `source/app.html` โดยตรง ไม่ต้องรัน `build.py` (สคริปต์นั้นใช้กับข้อมูล Motorlance จากไฟล์ docx เท่านั้น) ให้รวมไฟล์แล้วรัน `assemble.py` ตามนี้ จากนั้น commit และ push ขึ้น GitHub Pages
   ```bash
   mkdir -p work && cp source/app.html source/data.js work/ && cp -r vendor fonts work/
   python3 source/assemble.py work        # ได้ work/index.html, work/<slug>/index.html, work/artifact.html
   cp work/index.html . && cp -r work/loy2569 work/loykrathong .
   ```
8. **ทดสอบแชร์:** ใช้**ลิงก์ใหม่ทุกครั้ง** เพราะ LINE จำภาพตัวอย่างของลิงก์เดิมไว้ และรอ 1–2 นาทีหลัง push ก่อนแชร์

> ⚠️ **เบอร์โทรเป็นข้อมูลสาธารณะ:** ทุกคนที่มีลิงก์เห็นเบอร์บน GitHub Pages ได้ ถ้าไม่ต้องการให้เผยแพร่ ให้เว้น `tel:''` ไว้

---

## 3. ข้อมูล (ส่วนที่แก้ทุกงาน)

### 3.1 รูปแบบข้อมูล

```js
// amb / als: 1 รายการ = 1 คัน = 1 หมุด
{name:'ชื่อจุด', at:'สถานที่หรือหน่วย', lat:13.xxxx, lng:100.xxxx, tel:'0xx-xxx-xxxx'}

// mtl: 1 ทีม มีได้หลายจุด (pts), เบอร์โทร 1 เบอร์ต่อทีม, note เช่นเวลาเลิกงาน (ไม่ใส่ก็ได้)
{name:'MTL ชื่อทีม', note:'ถึง 21.00 น.', tel:'', pts:[{at:'จุด...', lat:.., lng:..}, ...]}

// hydro: ช่วงแม่น้ำระหว่างสะพาน (from/to = ลำดับใน HYDRO.bridges), base = ตำแหน่งไอคอนเรือ
{name:'HYDROLANCE รพ....', tel:'', from:0, to:1, color:'--hydro-a', base:{lat:..,lng:..}}
```

- `tel:''` (เว้นว่าง) จะแสดงว่า "โทร: รอข้อมูลเบอร์โทร"
- ลำดับในรายการคือเลขบนหมุด เริ่มจาก 1
- หาพิกัดได้จาก Google Maps: คลิกขวาที่จุด แล้วคัดลอกตัวเลขบรรทัดแรก (lat, lng)
- `amb` แสดงคำบรรยายใต้ชื่อว่า "ที่ + at" ส่วน `als` แสดง `at` ตรง ๆ (ใช้ระบุชื่อหน่วย)

### 3.2 ข้อมูลงานลอยกระทง 2569 (ฉบับล่าสุด)

> เบอร์โทรถูกลบออกจาก template นี้แล้ว (ใช้เบอร์ของงานนั้น ๆ ใส่ใหม่ทุกครั้ง)

```js
// tel: เบอร์โทรของรถแต่ละคัน — ใส่ระหว่าง '' เช่น tel:'0xx-xxx-xxxx' เว้นว่างไว้จะขึ้น "รอข้อมูลเบอร์โทร"
const LOY = {
  amb: [
    {name:'จุดจอดวัดวิมุต', at:'วัดวิมุตยาราม', lat:13.7880, lng:100.5040, tel:''},
    {name:'จุดจอดจรัญสนิทวงศ์', at:'สะพานพระปกเกล้า', lat:13.7395, lng:100.4985, tel:''},
    {name:'จุดจอดบางซื่อ', at:'สน.ดอนเมือง', lat:13.9170, lng:100.5960, tel:''},
    {name:'จุดจอดดินแดง', at:'วัดเสมียนนารี', lat:13.8255, lng:100.5550, tel:''},
    {name:'จุดจอดลาดพร้าว', at:'สำนักงานเขตลาดพร้าว', lat:13.803651252328965, lng:100.60739469538208, tel:''},
    {name:'จุดจอดบึงกุ่ม', at:'สำนักงานเขตบึงกุ่ม', lat:13.7858, lng:100.6680, tel:''},
    {name:'จุดจอดศบฉ.', at:'ถนนทรงวาด', lat:13.7393, lng:100.5080, tel:''},
    {name:'จุดจอดอุโมงค์พระลาน', at:'วัดภูเขาทอง', lat:13.7538, lng:100.5066, tel:''}
  ],
  // Motorlance ที่ available เวรบ่ายวันลอยกระทง: 1 ทีม อาจประจำได้หลายจุด
  mtl: [
    {name:'MTL วรจักร', tel:'', pts:[{at:'จุดรพ.กลาง', lat:13.74717627219551, lng:100.5093483091106},{at:'จุดรพ.บุษราคัม', lat:13.889737219263488, lng:100.65719722606933}]},
    {name:'MTL ตากสิน', tel:'', pts:[{at:'จุดตลาดพลู', lat:13.722506025609492, lng:100.47838426839537},{at:'จุดรพ.มิตรประชา', lat:13.712245855507414, lng:100.43191893955947}]},
    {name:'MTL เจริญกรุง', tel:'', pts:[{at:'จุดสดพ.ทุ่งครุ', lat:13.619148811715029, lng:100.51052372421509}]},
    {name:'MTL บางนา กทม.', note:'ถึง 21.00 น.', tel:'', pts:[{at:'จุดไบเทค บางนา', lat:13.669621685771066, lng:100.6101542953801}]},
    {name:'MTL รัตนประชารักษ์', tel:'', pts:[{at:'จุดรพ.รัตนประชารักษ์', lat:13.91000512810429, lng:100.75298972421947}]},
    {name:'MTL เลียบวารี', tel:'', pts:[{at:'จุดรพ.เวชการุณย์รัศมิ์', lat:13.86126162922206, lng:100.85792925681827},{at:'จุดคู้คลองสิบ ซอย 14', lat:13.902193216902171, lng:100.81084033922498}]},
    {name:'MTL ราชพิพัฒน์', tel:'', pts:[{at:'จุดรพ.ราชพิพัฒน์', lat:13.73101781992869, lng:100.3670922242168},{at:'จุดสวนบางแคภิรมย์', lat:13.7140, lng:100.4070}]},
    {name:'MTL นคราภิบาล', tel:'', pts:[{at:'จุดสถาบันเทคโนโลยีพระจอมเกล้าเจ้าคุณทหารลาดกระบัง', lat:13.7299, lng:100.7782}]}
  ],
  // รถ ALS ของโรงพยาบาล ประจำจุดจัดงาน (name = จุดงาน, at = หน่วย)
  als: [
    {name:'ป้อมมหากาฬ', at:'รถ ALS รพ.เวชการุณย์รัศมิ์', lat:13.7556, lng:100.5050, tel:''},
    {name:'ป้อมพระสุเมรุ (สวนสันติชัยปราการ)', at:'รถ ALS รพ.สิรินธร', lat:13.7638, lng:100.4955, tel:''},
    {name:'งานลอยกระทง สะพานพระราม 8', at:'รถ ALS รพ.กลาง', lat:13.7703, lng:100.5000, tel:''},
    {name:'สวนสาธารณะเฉลิมพระเกียรติ 6 รอบพระชนมพรรษา (สะพานพระราม 9)', at:'รถ ALS รพ.เจริญกรุงประชารักษ์', lat:13.6840, lng:100.5150, tel:''},
    {name:'คลองโอ่งอ่าง (งานดิวาลี ลิตเติ้ลอินเดีย)', at:'รถ ALS รพ.หลวงพ่อทวีศักดิ์ฯ', lat:13.7450, lng:100.5005, tel:''}
  ]
};
const LOY_KIND = {
  amb:{list:'loyList', tag:'รถพยาบาล standby ศูนย์เอราวัณ', color:'--loy-amb', z:500, sub:p=>'ที่ '+p.at},
  als:{list:'loyListAls', tag:'รถ ALS โรงพยาบาล', color:'--loy-als', z:550, sub:p=>p.at},
  mtl:{list:'loyListMtl', tag:'Motorlance เวรบ่าย', color:'--loy-mtl', z:600, sub:p=>'ที่ '+p.at}
};
```

### 3.3 แม่น้ำเจ้าพระยาและ HYDROLANCE

`RIVER` คือเส้นกึ่งกลางแม่น้ำเจ้าพระยา (298 จุด จากเหนือลงใต้) สร้างจากแนวเขตปกครองที่ลากตามกลางลำน้ำด้วย `source/river.py` **ใช้ซ้ำได้ทุกงาน ไม่ต้องแก้**

สะพานอ้างอิงด้วยลำดับจุดใน `RIVER` ได้แก่ ปิ่นเกล้า = 52, ตากสิน = 252, พระราม 9 = 292 ถ้าต้องการเพิ่มสะพานอื่น ให้หาลำดับจุดที่ใกล้สะพานนั้นที่สุด

```js
// แม่น้ำเจ้าพระยา: เส้นกึ่งกลางลำน้ำ ได้จากแนวเขตปกครองที่ลากตามกลางแม่น้ำ (เหนือ→ใต้)
const RIVER = [[13.81314,100.51523],[13.81303,100.5154],[13.81291,100.51555],[13.81268,100.51582],[13.81233,100.5161],[13.81198,100.51633],[13.81093,100.51681],[13.81018,100.51711],[13.80991,100.51721],[13.80939,100.51734],[13.80916,100.51739],[13.80874,100.51746],[13.80847,100.51748],[13.80749,100.51756],[13.80672,100.5176],[13.80583,100.51766],[13.80496,100.51765],[13.80462,100.51762],[13.80398,100.51754],[13.80375,100.51751],[13.80291,100.51731],[13.80205,100.51705],[13.80122,100.51677],[13.80068,100.51658],[13.8005,100.51653],[13.80033,100.51649],[13.8003,100.51669],[13.79922,100.51622],[13.79822,100.51584],[13.79713,100.51528],[13.79557,100.51412],[13.79336,100.51225],[13.79121,100.51037],[13.78925,100.50839],[13.78917,100.50831],[13.78883,100.50797],[13.78638,100.50587],[13.78632,100.50582],[13.78623,100.50575],[13.78587,100.50544],[13.78373,100.50384],[13.78117,100.50257],[13.78104,100.50252],[13.78097,100.50249],[13.7753,100.50009],[13.77291,100.49904],[13.77139,100.49838],[13.76885,100.49723],[13.76824,100.49696],[13.76567,100.49493],[13.76481,100.49407],[13.76403,100.4933],[13.76191,100.491],[13.76183,100.49091],[13.7616,100.49072],[13.76147,100.49062],[13.76134,100.49053],[13.76121,100.49043],[13.76108,100.49033],[13.76095,100.49024],[13.76082,100.49015],[13.76069,100.49006],[13.76055,100.48997],[13.76042,100.48988],[13.76028,100.4898],[13.76012,100.48969],[13.76001,100.48963],[13.75987,100.48955],[13.75969,100.48944],[13.75959,100.48939],[13.75945,100.48931],[13.75931,100.48924],[13.75917,100.48916],[13.75903,100.48909],[13.75888,100.48902],[13.75874,100.48895],[13.75859,100.48889],[13.75845,100.48882],[13.7583,100.48876],[13.75815,100.48869],[13.758,100.48863],[13.75785,100.48858],[13.75771,100.48852],[13.75755,100.48846],[13.7574,100.48841],[13.75725,100.48836],[13.7571,100.48831],[13.75695,100.48826],[13.7568,100.48821],[13.75664,100.48817],[13.75649,100.48813],[13.75633,100.48808],[13.75618,100.48804],[13.75603,100.48801],[13.75587,100.48797],[13.75571,100.48794],[13.75556,100.4879],[13.7554,100.48787],[13.75524,100.48784],[13.75509,100.48782],[13.75493,100.48779],[13.75477,100.48777],[13.75461,100.48775],[13.75446,100.48773],[13.7543,100.48771],[13.75414,100.48769],[13.75398,100.48768],[13.75382,100.48766],[13.75366,100.48765],[13.7535,100.48764],[13.75335,100.48764],[13.75319,100.48763],[13.75303,100.48763],[13.75287,100.48762],[13.75271,100.48763],[13.75255,100.48763],[13.75239,100.48763],[13.75223,100.48764],[13.75207,100.48764],[13.75191,100.48765],[13.75175,100.48766],[13.7516,100.48767],[13.75144,100.48769],[13.75128,100.4877],[13.75112,100.48772],[13.75096,100.48774],[13.75081,100.48776],[13.75065,100.48779],[13.75049,100.48781],[13.75033,100.48784],[13.75018,100.48787],[13.75002,100.4879],[13.74986,100.48793],[13.74971,100.48796],[13.74955,100.488],[13.7494,100.48804],[13.74924,100.48808],[13.74909,100.48812],[13.74894,100.48816],[13.74878,100.4882],[13.74863,100.48825],[13.74848,100.4883],[13.74833,100.48835],[13.74824,100.48838],[13.74812,100.48842],[13.74803,100.48845],[13.74788,100.48851],[13.74773,100.48856],[13.74758,100.48862],[13.74743,100.48868],[13.74728,100.48874],[13.74714,100.48881],[13.74699,100.48887],[13.74685,100.48894],[13.7467,100.48901],[13.74656,100.48908],[13.74642,100.48915],[13.74627,100.48922],[13.74613,100.4893],[13.74599,100.48937],[13.74585,100.48945],[13.74571,100.48953],[13.74558,100.48961],[13.74544,100.48969],[13.7453,100.48978],[13.74517,100.48986],[13.74503,100.48995],[13.7449,100.49004],[13.74477,100.49013],[13.74464,100.49022],[13.74451,100.49032],[13.74438,100.49041],[13.74425,100.49051],[13.74412,100.4906],[13.744,100.4907],[13.74387,100.4908],[13.74375,100.49091],[13.74362,100.49101],[13.7435,100.49111],[13.74338,100.49122],[13.74326,100.49133],[13.74255,100.49188],[13.74232,100.49205],[13.74176,100.49248],[13.74085,100.49372],[13.74079,100.49381],[13.74067,100.49396],[13.73996,100.49577],[13.73929,100.4976],[13.73909,100.49815],[13.73896,100.49873],[13.7387,100.49992],[13.73867,100.50006],[13.73812,100.50253],[13.73776,100.50404],[13.73772,100.50421],[13.7377,100.50431],[13.73751,100.50509],[13.73746,100.5053],[13.73742,100.50545],[13.73737,100.50561],[13.73732,100.50577],[13.73727,100.50592],[13.73722,100.50607],[13.73717,100.50623],[13.73711,100.50638],[13.73708,100.50646],[13.73705,100.50653],[13.73699,100.50668],[13.73692,100.50683],[13.73686,100.50698],[13.73679,100.50712],[13.73672,100.50727],[13.73664,100.50741],[13.73657,100.50756],[13.73649,100.5077],[13.73641,100.50784],[13.73632,100.50798],[13.73624,100.50812],[13.73615,100.50825],[13.73606,100.50839],[13.73597,100.50852],[13.73588,100.50865],[13.73578,100.50878],[13.73569,100.50891],[13.73559,100.50904],[13.73549,100.50917],[13.73538,100.50929],[13.73528,100.50941],[13.73517,100.50953],[13.73506,100.50965],[13.73495,100.50977],[13.73484,100.50988],[13.73473,100.51],[13.73464,100.51008],[13.73458,100.51014],[13.73449,100.51022],[13.73317,100.51096],[13.73121,100.51187],[13.73066,100.51204],[13.73023,100.51215],[13.72981,100.51225],[13.72944,100.51234],[13.72897,100.51246],[13.72836,100.51254],[13.72738,100.51268],[13.72665,100.51275],[13.72571,100.51276],[13.72429,100.51285],[13.72031,100.51247],[13.71991,100.51236],[13.71942,100.51218],[13.71933,100.51215],[13.71826,100.51185],[13.71738,100.51139],[13.71702,100.5112],[13.71688,100.51112],[13.71517,100.51021],[13.7134,100.509],[13.71231,100.50819],[13.71196,100.50794],[13.71153,100.50761],[13.7103,100.50639],[13.70824,100.50414],[13.70638,100.50123],[13.70512,100.49874],[13.70509,100.49867],[13.70482,100.49815],[13.70304,100.49496],[13.70176,100.4932],[13.70086,100.49231],[13.70058,100.49203],[13.69922,100.49101],[13.69776,100.49029],[13.69629,100.48995],[13.69496,100.49004],[13.69484,100.49005],[13.69462,100.49011],[13.6934,100.49046],[13.69193,100.49144],[13.69041,100.49271],[13.68937,100.49408],[13.68842,100.49562],[13.68778,100.49692],[13.687,100.49928],[13.68681,100.50014],[13.68598,100.504],[13.68576,100.50603],[13.68574,100.50623],[13.6856,100.50746],[13.68514,100.5107],[13.68447,100.51318],[13.68323,100.51602],[13.68278,100.51679],[13.68245,100.51736],[13.68171,100.51867],[13.68021,100.52082],[13.67841,100.52279]];
const HYDRO = {
  bridges:[
    {name:'สะพานสมเด็จพระปิ่นเกล้า', i:52},
    {name:'สะพานสมเด็จพระเจ้าตากสิน', i:252},
    {name:'สะพานพระราม 9', i:292, dir:'left'}
  ],
  zones:[
    {name:'HYDROLANCE รพ.ตากสิน', tel:'', from:0, to:1, color:'--hydro-a', base:{lat:13.730736042473758,lng:100.50859015120231}},
    {name:'HYDROLANCE รพ.เจริญกรุงประชารักษ์', tel:'', from:1, to:2, color:'--hydro-b', base:{lat:13.694783839408018,lng:100.49465473955917}}
  ]
};
const hydroPath = z => RIVER.slice(HYDRO.bridges[z.from].i, HYDRO.bridges[z.to].i+1);
```

---

## 4. HTML

แท็บ (วางรวมกับแท็บอื่นใน `.tabs`):

```html
<button class="tab loy" role="tab" id="tabLoy" aria-selected="false" aria-controls="viewLoy" type="button">ลอยกระทง 24 พ.ย.</button>
```

เนื้อหาแท็บ:

```html
  <div id="viewLoy" role="tabpanel" aria-labelledby="tabLoy" hidden>
    <div class="loy-hero">
      <span class="moon" aria-hidden="true"></span>
      <svg class="waves" viewBox="0 0 400 26" preserveAspectRatio="none" aria-hidden="true"><path d="M0 14 Q25 4 50 14 T100 14 T150 14 T200 14 T250 14 T300 14 T350 14 T400 14 V26 H0Z" fill="#7dd3fc"/><path d="M0 19 Q25 11 50 19 T100 19 T150 19 T200 19 T250 19 T300 19 T350 19 T400 19 V26 H0Z" fill="#38bdf8" opacity=".7"/></svg>
      <svg class="kt" viewBox="0 0 58 44" aria-hidden="true"><path d="M29 4v14" stroke="#ffd36b" stroke-width="2"/><ellipse cx="29" cy="4" rx="2.5" ry="3.5" fill="#ffb703"/><path d="M14 30 Q20 12 29 18 Q38 12 44 30Z" fill="#f472b6"/><path d="M20 30 Q24 18 29 22 Q34 18 38 30Z" fill="#fbcfe8"/><path d="M6 30 h46 l-5 8 H11Z" fill="#22c55e"/><path d="M6 30 h46" stroke="#15803d" stroke-width="2"/></svg>
      <div class="inner">
        <span class="eyebrow">งานลอยกระทง · วันอังคารที่ 24 พฤศจิกายน 2569</span>
        <h2 class="loy-title">ศูนย์เอราวัณจัดรถพยาบาลเข้า <em>standby</em> ตามจุดจอดดังนี้</h2>
        <div class="loy-chips" role="group" aria-label="กรองตามประเภท"><button type="button" class="loy-chip all" data-filter="all" aria-pressed="true"><b>✓</b>ทั้งหมด</button><button type="button" class="loy-chip amb" data-filter="amb" aria-pressed="false"><b data-count="amb">8</b>จุดรถพยาบาล standby ศูนย์เอราวัณ</button><button type="button" class="loy-chip als" data-filter="als" aria-pressed="false"><b data-count="als">5</b>รถ ALS โรงพยาบาล</button><button type="button" class="loy-chip mtl" data-filter="mtl" aria-pressed="false"><b data-count="mtl">8</b>ทีม Motorlance</button><button type="button" class="loy-chip hydro" data-filter="hydro" aria-pressed="false"><b>2</b>HYDROLANCE</button></div>
        <p class="loy-hint">กดป้ายด้านบนเพื่อดูเฉพาะประเภทนั้น · กดซ้ำเพื่อดูทั้งหมด</p>
      </div>
    </div>
    <div class="main loy-main">
      <div class="mapbox">
        <div id="loyMap" role="application" aria-label="แผนที่กรุงเทพมหานคร จุด standby งานลอยกระทง"></div>
        <div class="toolbar"><span class="seg" role="group" aria-label="พื้นหลังแผนที่"><button class="btn" data-base="sat" aria-pressed="true" type="button">ดาวเทียม</button><button class="btn" data-base="street" aria-pressed="false" type="button">แผนที่ถนน</button></span><button class="btn" id="loyFit" type="button">ดูทุกจุด</button><button class="btn" id="loyRiver" type="button">ซูมแม่น้ำเจ้าพระยา</button><button class="btn" id="loyOld" type="button">ซูมโซนเกาะรัตนโกสินทร์</button></div>
      </div>
      <aside class="panel loy-panel">
        <section data-kind="amb">
          <div class="loy-sec-h amb"><span>รถพยาบาล standby ศูนย์เอราวัณ</span><small><b data-count="amb">–</b> จุด</small></div>
          <ul class="loy-list" id="loyList"></ul>
        </section>
        <section data-kind="als">
          <div class="loy-sec-h als"><span>รถ ALS โรงพยาบาล ประจำจุดงาน</span><small><b data-count="als">–</b> คัน</small></div>
          <ul class="loy-list" id="loyListAls"></ul>
        </section>
        <section data-kind="hydro">
          <div class="loy-sec-h hydro"><span>HYDROLANCE เรือการแพทย์ฉุกเฉิน</span><small><b>2</b> เขตลำน้ำ</small></div>
          <ul class="loy-list" id="loyListHydro"></ul>
        </section>
        <section data-kind="mtl">
          <div class="loy-sec-h mtl"><span>Motorlance เวรบ่าย</span><small><b data-count="mtl">–</b> ทีม · <b data-count="mtlpts">–</b> จุด</small></div>
          <ul class="loy-list" id="loyListMtl"></ul>
        </section>
      </aside>
    </div>
  </div>
```

---

## 5. CSS

```css
/* Loy Krathong standby — festival night: indigo sky, moon gold, river teal, lotus pink */
:root{--loy-night:#1b1f4b;--loy-dusk:#45307f;--loy-river:#0e7490;--loy-moon:#ffd36b;--loy-lotus:#e8557a;
  --loy-amb:#e23d4b;--hydro-a:#0ea5e9;--hydro-b:#14b8a6;--loy-als:#6d4fd8;--loy-mtl:#f08a12;--loy-soft:#f5f2ff;--loy-soft-2:#ebe5ff;--loy-water:#e9effc;--loy-line:#9aa6d6;--loy-ink:#2a2560}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--loy-soft:#1e1c36;--loy-soft-2:#2a2650;--loy-water:#172038;--loy-line:#46507e;--loy-ink:#d9d4ff}}
:root[data-theme="dark"]{--loy-soft:#1e1c36;--loy-soft-2:#2a2650;--loy-water:#172038;--loy-line:#46507e;--loy-ink:#d9d4ff}
.tab.loy[aria-selected="true"]{background:linear-gradient(120deg,var(--loy-dusk),var(--loy-lotus));color:#fff}
body.loy-mode .wrap>header{display:none}
#viewLoy{display:flex;flex-direction:column;gap:14px}
#viewLoy[hidden]{display:none}
.loy-hero{position:relative;overflow:hidden;border-radius:14px;color:#fff;padding:22px 24px 30px;
  background:
    radial-gradient(1.5px 1.5px at 12% 20%,#fff 50%,transparent 51%),radial-gradient(1.5px 1.5px at 30% 12%,#fff 50%,transparent 51%),
    radial-gradient(1px 1px at 46% 30%,#fff 50%,transparent 51%),radial-gradient(1.5px 1.5px at 62% 14%,#fff 50%,transparent 51%),
    radial-gradient(1px 1px at 72% 40%,#fff 50%,transparent 51%),radial-gradient(1px 1px at 22% 44%,#fff 50%,transparent 51%),
    linear-gradient(165deg,var(--loy-night) 0%,var(--loy-dusk) 58%,var(--loy-river) 100%)}
.loy-hero .moon{position:absolute;right:8%;top:22px;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle at 40% 38%,#fff6d6,var(--loy-moon) 70%);box-shadow:0 0 0 14px rgba(255,211,107,.14),0 0 60px 10px rgba(255,211,107,.45)}
.loy-hero .waves{position:absolute;left:0;bottom:0;width:100%;height:26px;opacity:.5}
.loy-hero .kt{position:absolute;right:18%;bottom:6px;width:58px;height:44px;animation:float 4s ease-in-out infinite}
@keyframes float{0%,100%{transform:translateY(0) rotate(-2deg)}50%{transform:translateY(-4px) rotate(2deg)}}
.loy-hero .inner{position:relative;display:flex;flex-direction:column;gap:6px;max-width:min(760px,78%)}
.loy-hero .eyebrow{color:rgba(255,255,255,.82)}
.loy-title{display:block;font:700 clamp(21px,2.8vw,32px)/1.25 var(--font-display);margin:0;text-wrap:balance;color:#fff}
.loy-title em{font-style:normal;color:var(--loy-moon)}
.loy-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}
.loy-chip{font:inherit;color:#fff;cursor:pointer;transition:background .15s,border-color .15s,opacity .15s;display:inline-flex;align-items:center;gap:8px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);border-radius:999px;padding:5px 12px 5px 6px;font-size:13.5px;backdrop-filter:blur(2px)}
.loy-chip:hover{background:rgba(255,255,255,.24)}
.loy-chip:focus-visible{outline:3px solid var(--loy-moon);outline-offset:2px}
.loy-chips:has([aria-pressed="true"]:not(.all)) .loy-chip[aria-pressed="false"]{opacity:.55}
.loy-chip[aria-pressed="true"]{background:#fff;color:var(--loy-night);border-color:#fff;font-weight:600}
.loy-chip.all b{background:var(--loy-dusk);font-size:13px}
.loy-hint{margin:2px 0 0;font-size:12.5px;color:rgba(255,255,255,.75)}
.loy-panel section[hidden]{display:none}
.loy-chip b{font:700 16px/1 var(--font-display);min-width:26px;height:26px;border-radius:13px;display:grid;place-items:center;color:#fff}
.loy-chip.hydro b{background:linear-gradient(120deg,#0ea5e9,#14b8a6);padding:0 2px}
.loy-chip.amb b{background:var(--loy-amb)}.loy-chip.als b{background:var(--loy-als)}.loy-chip.mtl b{background:var(--loy-mtl)}.loy-chip.time b{background:var(--loy-river);font-size:13px;padding:0 6px}
.loy-main{align-items:start;min-height:0}
.loy-main .mapbox{border-color:var(--loy-line);background:var(--loy-water);height:clamp(520px,78vh,820px);position:sticky;top:max(12px,env(safe-area-inset-top,0px))}
#loyMap{position:absolute;inset:0;background:var(--loy-water)}
.loy-tiles{filter:saturate(.55) brightness(1.04)}
#loyFit{background:var(--loy-night);color:#fff;border-color:var(--loy-night)}
.loy-ico{position:relative;width:46px;height:34px;display:grid;place-items:center;background:#fff;border-radius:11px;border:2.5px solid var(--loy-amb);box-shadow:0 0 0 4px rgba(226,61,75,.22),0 3px 8px rgba(0,0,0,.3)}
.loy-ico.mtl{border-color:var(--loy-mtl);box-shadow:0 0 0 4px rgba(240,138,18,.25),0 3px 8px rgba(0,0,0,.3)}
.loy-ico svg{width:38px;height:26px}
.loy-ico span{position:absolute;top:-10px;right:-10px;min-width:21px;height:21px;border-radius:11px;background:var(--loy-amb);color:#fff;font:700 12px/21px var(--font-display);text-align:center;border:2px solid #fff}
.loy-ico.mtl span{background:var(--loy-mtl)}
.loy-ico.hydro{border-color:var(--hc);box-shadow:0 0 0 4px rgba(14,165,233,.28),0 3px 8px rgba(0,0,0,.3)}
.loy-n.hydro{font-size:14px}
.bridge-label{background:#1b1f4b;color:#fff;border:0;border-radius:6px;font:600 12px var(--font-body);padding:2px 8px;box-shadow:0 2px 6px rgba(0,0,0,.3)}
.bridge-label::before{display:none}
.loy-far .bridge-label{display:none}
.seg{display:inline-flex}
.seg .btn{border-radius:0}
.seg .btn:first-child{border-radius:999px 0 0 999px}
.seg .btn:last-child{border-radius:0 999px 999px 0;margin-left:-1px}
.seg .btn[aria-pressed="true"]{background:var(--loy-dusk);border-color:var(--loy-dusk);color:#fff}
#loyRiver{background:var(--surface);color:var(--loy-ink);border-color:var(--loy-line)}
.loy-ico.als{border-color:var(--loy-als);box-shadow:0 0 0 4px rgba(109,79,216,.25),0 3px 8px rgba(0,0,0,.3)}
.loy-ico.als span{background:var(--loy-als)}
.loy-ico{transition:transform .15s}
.loy-far .loy-ico{transform:scale(.72)}
#loyOld{background:var(--surface);color:var(--loy-ink);border-color:var(--loy-line)}
.loy-panel{border-color:var(--loy-line)}
.loy-panel section{gap:12px}
.loy-sec-h{display:flex;align-items:center;justify-content:space-between;gap:8px;border-radius:10px;padding:9px 12px;color:#fff;font:600 16px/1.2 var(--font-display)}
.loy-sec-h.amb{background:linear-gradient(110deg,#c2283a,var(--loy-amb))}
.loy-sec-h.als{background:linear-gradient(110deg,#5536c4,var(--loy-als))}
.loy-sec-h.hydro{background:linear-gradient(110deg,#0369a1,#0ea5e9 55%,#14b8a6)}
.loy-sec-h.mtl{background:linear-gradient(110deg,#d9700a,var(--loy-mtl))}
.loy-sec-h small{font:500 13px var(--font-body);background:rgba(255,255,255,.22);border-radius:999px;padding:2px 10px}
.loy-sec-h small b{font:700 15px var(--font-display)}
.loy-list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.loy-item{background:var(--loy-soft);border-radius:10px;border:1px solid transparent;transition:border-color .15s}
.loy-item:hover{border-color:var(--loy-line)}
.loy-tel{display:block;font:500 13px var(--font-body);color:var(--calm);padding:0 10px 8px 48px;text-decoration:none;font-variant-numeric:tabular-nums}
a.loy-tel{font-weight:600}
.loy-tel.none{color:var(--muted)}
.loy-team .loy-tel{padding:0 0 2px 38px}
.loy-row{display:grid;grid-template-columns:auto minmax(0,1fr);gap:0 10px;align-items:center;width:100%;text-align:left;font:inherit;color:var(--ink);background:var(--loy-soft);border:1px solid transparent;border-radius:10px;padding:8px 10px;cursor:pointer;transition:background .15s,border-color .15s}
.loy-item>.loy-row{background:none;padding-bottom:3px}
.loy-row:hover{background:var(--loy-soft-2);border-color:var(--loy-line)}
.loy-item>.loy-row:hover{background:none;border-color:transparent}
.loy-row:focus-visible{outline:3px solid var(--loy-dusk);outline-offset:2px}
.loy-row .nm{font:600 15.5px/1.3 var(--font-display);color:var(--loy-ink)}
.loy-row .at{grid-column:2;font-size:13px;color:var(--muted)}
.loy-row .at em{font-style:normal;color:var(--signal)}
.loy-n{grid-row:span 2;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;color:#fff;font:700 13px var(--font-display);background:var(--loy-amb);box-shadow:0 0 0 3px rgba(226,61,75,.18)}
.loy-n.als{background:var(--loy-als);box-shadow:0 0 0 3px rgba(109,79,216,.2)}
.loy-team{background:var(--loy-soft);border-radius:10px;padding:8px 10px;display:flex;flex-direction:column;gap:6px}
.loy-team-h{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.loy-team-h .nm{font:600 15.5px/1.3 var(--font-display);color:var(--loy-ink)}
.loy-team-h .loy-n{grid-row:auto}
.loy-note{font:600 12px var(--font-body);color:#fff;background:var(--loy-mtl);border-radius:999px;padding:1px 9px}
.loy-pts{display:flex;flex-wrap:wrap;gap:6px;padding-left:38px}
.loy-pt{font:500 13px var(--font-body);color:var(--ink);background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:4px 11px;cursor:pointer;text-align:left}
.loy-pt:hover{border-color:var(--loy-mtl)}
.loy-pt:focus-visible{outline:3px solid var(--loy-dusk);outline-offset:2px}
.loy-pt em{font-style:normal;color:var(--signal)}
.loy-n.mtl{background:var(--loy-mtl);box-shadow:0 0 0 3px rgba(240,138,18,.2)}
@media (max-width:900px){.loy-main .mapbox{position:relative;top:0;height:68vh}}
@media (max-width:600px){.loy-hero{padding:18px 16px 30px}.loy-hero .inner{max-width:100%;padding-right:44px}.loy-hero .moon{width:38px;height:38px;right:14px;top:14px;box-shadow:0 0 0 8px rgba(255,211,107,.14),0 0 30px 6px rgba(255,211,107,.45)}.loy-hero .kt{right:12px;width:44px}}
```

---

## 6. JavaScript

### 6.1 ตัวช่วยที่ใช้ร่วมกับหน้าหลัก

```js
const D = window.MTL_DATA, R_KM = 3;
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const TILE_URL='https://tile.openstreetmap.org/{z}/{x}/{y}.png', TILE_OPT={maxZoom:19,attribution:'© <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>'};
const gmaps = p => 'https://www.google.com/maps/dir/?api=1&destination='+p.lat+','+p.lng;
```

### 6.2 ไอคอน หมุด และการวาดแผนที่ (`initLoy`)

```js
const LOY_ALL = () => [...LOY.amb,...LOY.als,...LOY.mtl.flatMap(t=>t.pts)];
const ICON_AMB = '<svg viewBox="0 0 40 28" width="40" height="28" aria-hidden="true"><path d="M3 6h21v15H3z" fill="#fff" stroke="#e23d4b" stroke-width="2"/><path d="M24 10h7l5 6v5H24z" fill="#fff" stroke="#e23d4b" stroke-width="2"/><path d="M27 12h4l3 4h-7z" fill="#90caf9"/><rect x="11.5" y="8.5" width="4" height="10" fill="#e23d4b"/><rect x="8.5" y="11.5" width="10" height="4" fill="#e23d4b"/><rect x="9" y="2.5" width="6" height="3" rx="1" fill="#1e88e5"/><circle cx="10" cy="22" r="3.2" fill="#263238" stroke="#fff" stroke-width="1.5"/><circle cx="30" cy="22" r="3.2" fill="#263238" stroke="#fff" stroke-width="1.5"/></svg>';
const ICON_MTL = '<svg viewBox="0 0 40 28" width="40" height="28" aria-hidden="true"><circle cx="9" cy="20" r="5.5" fill="none" stroke="#263238" stroke-width="2.6"/><circle cx="31" cy="20" r="5.5" fill="none" stroke="#263238" stroke-width="2.6"/><path d="M9 20l6-9h9l4 9" fill="none" stroke="#263238" stroke-width="2.4" stroke-linejoin="round"/><path d="M14 12h12l3 5H16z" fill="#f08a12"/><rect x="16" y="5" width="9" height="7" rx="1.5" fill="#fff" stroke="#f08a12" stroke-width="1.6"/><rect x="19.6" y="6" width="1.8" height="5" fill="#e23d4b"/><rect x="18" y="7.6" width="5" height="1.8" fill="#e23d4b"/><path d="M26 11l4-4h3" fill="none" stroke="#263238" stroke-width="2.2" stroke-linecap="round"/><circle cx="34" cy="6" r="1.6" fill="#1e88e5"/></svg>';
const ICON_BOAT = '<svg viewBox="0 0 40 28" width="40" height="28" aria-hidden="true"><path d="M3 17h34l-5 7H8z" fill="var(--hc)"/><path d="M10 9h16l4 8H8z" fill="#fff" stroke="var(--hc)" stroke-width="2"/><rect x="16.2" y="10.5" width="3" height="5.5" fill="#e23d4b"/><rect x="14.9" y="11.8" width="5.6" height="2.9" fill="#e23d4b"/><rect x="22" y="11" width="5" height="4" rx="1" fill="#90caf9"/><path d="M2 26q4-3 8 0t8 0 8 0 8 0 6 0" fill="none" stroke="#38bdf8" stroke-width="1.8"/></svg>';
const ICON_ALS = ICON_AMB.replace(/#e23d4b/g,'#6d4fd8');
let loyMap=null; const loyMarkers=[];
const LOY_G={};  // layer group ต่อประเภท ใช้กรองการแสดงผล
const telHtml=t=>t?'<a class="loy-tel" href="tel:'+t.replace(/[^0-9+]/g,'')+'">โทร '+t+'</a>':'<span class="loy-tel none">โทร: รอข้อมูลเบอร์โทร</span>';
const telPop=t=>'<br>'+(t?'โทร <a href="tel:'+t.replace(/[^0-9+]/g,'')+'">'+t+'</a>':'<span style="color:var(--muted)">โทร: รอข้อมูลเบอร์โทร</span>');
function loyIcon(kind,n){return L.divIcon({className:'',html:'<div class="loy-ico '+kind+'">'+({amb:ICON_AMB,als:ICON_ALS,mtl:ICON_MTL})[kind]+'<span>'+n+'</span></div>',iconSize:[46,34],iconAnchor:[23,17]});}
function initLoy(){
  if(loyMap){setTimeout(()=>loyMap.invalidateSize(),30);return;}
  loyMap=L.map('loyMap',{zoomControl:false,zoomSnap:0.25,center:[13.75,100.55],zoom:11});
  L.control.zoom({position:'bottomright'}).addTo(loyMap);
  ['hydro','amb','als','mtl'].forEach(k=>LOY_G[k]=L.layerGroup().addTo(loyMap));
  // พื้นหลัง: ภาพดาวเทียม Esri World Imagery (ไม่ต้องใช้ API key) + ชื่อสถานที่ / สลับเป็นแผนที่ถนน OSM ได้
  const sat=L.layerGroup([
    L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',{maxZoom:19,maxNativeZoom:19,attribution:'ภาพดาวเทียม © Esri, Maxar, Earthstar Geographics'}),
    L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/Reference/World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}',{maxZoom:19,maxNativeZoom:19,opacity:.9})
  ]);
  const street=L.tileLayer(TILE_URL,{...TILE_OPT,className:'loy-tiles'});
  const dist=L.geoJSON(D.districts,{interactive:false}).addTo(loyMap);
  const setBase=k=>{
    [sat,street].forEach(l=>loyMap.removeLayer(l));(k==='sat'?sat:street).addTo(loyMap);
    dist.setStyle(k==='sat'?{color:'#ffffff',opacity:.55,weight:1.2,fillOpacity:0}:{color:css('--loy-line'),opacity:1,weight:1.2,fillColor:css('--loy-water'),fillOpacity:.25});
    document.querySelectorAll('[data-base]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.base===k)));
  };
  document.querySelectorAll('[data-base]').forEach(b=>b.onclick=()=>setBase(b.dataset.base));
  setBase('sat');
  // HYDROLANCE: แนวแม่น้ำที่แต่ละโรงพยาบาลดูแล
  HYDRO.zones.forEach(z=>{
    const path=hydroPath(z), col=css(z.color);
    L.polyline(path,{color:'#ffffff',weight:17,opacity:.55,interactive:false,lineCap:'round'}).addTo(LOY_G.hydro);
    const line=L.polyline(path,{color:col,weight:11,opacity:.9,lineCap:'round'}).addTo(LOY_G.hydro)
      .bindPopup('<div class="pop"><b>'+z.name+'</b><span class="tag" style="background:'+col+'">เรือการแพทย์ฉุกเฉิน</span><br>ดูแลแม่น้ำเจ้าพระยา<br>'+HYDRO.bridges[z.from].name+' → '+HYDRO.bridges[z.to].name+telPop(z.tel)+'</div>');
    z.line=line;
    L.marker([z.base.lat,z.base.lng],{icon:L.divIcon({className:'',html:'<div class="loy-ico hydro" style="--hc:'+col+'">'+ICON_BOAT+'</div>',iconSize:[46,34],iconAnchor:[23,17]}),title:z.name,zIndexOffset:450})
      .bindPopup(()=>line.getPopup().getContent()).addTo(LOY_G.hydro);
  });
  HYDRO.bridges.forEach(b=>{const p=RIVER[b.i];
    L.circleMarker(p,{radius:6,color:'#1b1f4b',weight:2.5,fillColor:'#ffffff',fillOpacity:1}).bindTooltip(b.name,{permanent:true,direction:b.dir||'right',offset:[b.dir==='left'?-8:8,0],className:'bridge-label'}).addTo(LOY_G.hydro);});
  const add=(p,kind,n)=>{
    const K=LOY_KIND[kind];
    const m=L.marker([p.lat,p.lng],{icon:loyIcon(kind,n),title:p.name,zIndexOffset:K.z})
      .bindPopup('<div class="pop"><b>'+p.name+'</b><span class="tag" style="background:'+css(K.color)+'">'+K.tag+'</span><br>'+K.sub(p)+telPop(p.tel)+'<br><a href="'+gmaps(p)+'" target="_blank" rel="noopener">นำทางด้วย Google Maps ↗</a></div>').addTo(LOY_G[kind]);
    loyMarkers.push(m);
    const li=document.createElement('li');
    li.className='loy-item';
    li.innerHTML='<button type="button" class="loy-row"><span class="loy-n '+kind+'">'+n+'</span><span class="nm">'+p.name+'</span><span class="at">'+K.sub(p)+'</span></button>'+telHtml(p.tel);
    li.firstChild.onclick=()=>{loyMap.flyTo([p.lat,p.lng],15,{duration:.5});setTimeout(()=>m.openPopup(),550);};
    document.getElementById(K.list).appendChild(li);
  };
  LOY.amb.forEach((p,i)=>add(p,'amb',i+1));
  LOY.als.forEach((p,i)=>add(p,'als',i+1));
  LOY.mtl.forEach((t,i)=>{
    const n=i+1, li=document.createElement('li');
    li.className='loy-team';
    li.innerHTML='<div class="loy-team-h"><span class="loy-n mtl">'+n+'</span><span class="nm">'+t.name+'</span>'+(t.note?'<span class="loy-note">'+t.note+'</span>':'')+'</div><div class="loy-pts"></div>'+telHtml(t.tel);
    const box=li.querySelector('.loy-pts');
    t.pts.forEach(p=>{
      const m=L.marker([p.lat,p.lng],{icon:loyIcon('mtl',n),title:t.name+' · '+p.at,zIndexOffset:LOY_KIND.mtl.z})
        .bindPopup('<div class="pop"><b>'+t.name+'</b><span class="tag" style="background:'+css('--loy-mtl')+'">Motorlance เวรบ่าย</span><br>ประจำ '+p.at+(t.note?'<br>เวลา: '+t.note:'')+telPop(t.tel)+'<br><a href="'+gmaps(p)+'" target="_blank" rel="noopener">นำทางด้วย Google Maps ↗</a></div>').addTo(LOY_G.mtl);
      loyMarkers.push(m);
      const b=document.createElement('button');b.type='button';b.className='loy-pt';
      b.textContent=p.at;
      b.onclick=()=>{loyMap.flyTo([p.lat,p.lng],15,{duration:.5});setTimeout(()=>m.openPopup(),550);};
      box.appendChild(b);
    });
    document.getElementById('loyListMtl').appendChild(li);
  });
  const sync=()=>document.getElementById('loyMap').classList.toggle('loy-far',loyMap.getZoom()<12.5);
  loyMap.on('zoomend',sync);
  const fitAll=()=>{loyMap.invalidateSize();loyMap.fitBounds(L.latLngBounds(LOY_ALL().map(p=>[p.lat,p.lng])).pad(.12));};
  // list rows for river zones
  HYDRO.zones.forEach(z=>{const li=document.createElement('li');li.className='loy-item';
    li.innerHTML='<button type="button" class="loy-row"><span class="loy-n hydro" style="background:'+css(z.color)+'">⛴</span><span class="nm">'+z.name+'</span><span class="at">'+HYDRO.bridges[z.from].name+' → '+HYDRO.bridges[z.to].name+'</span></button>'+telHtml(z.tel);
    li.firstChild.onclick=()=>{loyMap.flyToBounds(z.line.getBounds().pad(.25),{duration:.6});setTimeout(()=>z.line.openPopup(),650);};
    document.getElementById('loyListHydro').appendChild(li);});
  fitAll();sync();
  // the panel beside the map sets its height; refit once layout and fonts settle, unless the viewer already moved the map
  let touched=false;loyMap.on('dragstart',()=>touched=true);loyMap.getContainer().addEventListener('wheel',()=>touched=true,{passive:true});
  const refit=()=>{if(!touched)fitAll();else loyMap.invalidateSize();};
  setTimeout(refit,250);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>setTimeout(refit,50));
}
```

### 6.3 ตัวกรองตามประเภท ปุ่มซูม และตัวนับ

```js
// กรองตามประเภท: กดป้ายด้านบน แผนที่และรายการจะเหลือเฉพาะประเภทนั้น / กดซ้ำหรือ "ทั้งหมด" เพื่อดูทุกประเภท
let loyFilter='all';
function loyBounds(){
  const ks=loyFilter==='all'?['amb','als','mtl','hydro']:[loyFilter], b=L.latLngBounds([]);
  ks.forEach(k=>LOY_G[k].eachLayer(l=>b.extend(l.getBounds?l.getBounds():l.getLatLng())));
  return b;
}
function setLoyFilter(k){
  loyFilter=(k===loyFilter&&k!=='all')?'all':k;
  document.querySelectorAll('[data-filter]').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.filter===loyFilter)));
  document.querySelectorAll('[data-kind]').forEach(sec=>sec.hidden=!(loyFilter==='all'||sec.dataset.kind===loyFilter));
  if(!loyMap)return;
  Object.entries(LOY_G).forEach(([kk,g])=>{const on=loyFilter==='all'||kk===loyFilter;if(on&&!loyMap.hasLayer(g))g.addTo(loyMap);if(!on)loyMap.removeLayer(g);});
  const b=loyBounds();if(b.isValid())loyMap.flyToBounds(b.pad(.15),{duration:.6,maxZoom:14});
}
document.querySelectorAll('[data-filter]').forEach(c=>c.onclick=()=>setLoyFilter(c.dataset.filter));
document.getElementById('loyFit').onclick=()=>{if(!loyMap)return;const b=loyBounds();loyMap.flyToBounds(b.pad(.12),{duration:.6,maxZoom:14});};
// โซนเกาะรัตนโกสินทร์ — จุดหนาแน่น ไอคอนซ้อนกันเมื่อดูทั้งเมือง
document.getElementById('loyRiver').onclick=()=>loyMap&&loyMap.flyToBounds(L.latLngBounds(RIVER.slice(HYDRO.bridges[0].i,HYDRO.bridges[2].i+1)).pad(.15),{duration:.6});
document.getElementById('loyOld').onclick=()=>loyMap&&loyMap.flyToBounds([[13.736,100.488],[13.776,100.514]],{duration:.6});
['amb','als','mtl'].forEach(k=>document.querySelectorAll('[data-count="'+k+'"]').forEach(e=>e.textContent=LOY[k].length));
document.querySelectorAll('[data-count="mtlpts"]').forEach(e=>e.textContent=LOY.mtl.reduce((a,t)=>a+t.pts.length,0));
```

### 6.4 การสลับแท็บ และการเปิดหน้าที่แท็บงานทันที

- `body.loy-mode` ซ่อนหัวเว็บ Motorlance เมื่ออยู่ในแท็บงาน
- `window.START_VIEW="loy"` (ใส่ไว้ในหน้าแชร์) หรือ `#loykrathong` ทำให้เปิดมาที่แท็บงานทันที

```js
const VIEWS={map:['viewMap','tabMap',''],list:['viewList','tabList','#hospitals'],loy:['viewLoy','tabLoy','#loykrathong']};
function showView(v){
  Object.entries(VIEWS).forEach(([k,[view,tab]])=>{const on=k===v;const el=document.getElementById(view);
    if(k==='map')el.style.display=on?'flex':'none';else el.hidden=!on;
    document.getElementById(tab).setAttribute('aria-selected',String(on));});
  // แท็บลอยกระทงมีหัวข้อของตัวเอง จึงซ่อนหัวเว็บ Motorlance
  document.body.classList.toggle('loy-mode',v==='loy');
  if(v==='list')renderDetail();else if(v==='loy')initLoy();else setTimeout(()=>map.invalidateSize(),30);
  try{history.replaceState(null,'',location.pathname+location.search+VIEWS[v][2]);}catch(e){}}
document.getElementById('tabMap').onclick=()=>showView('map');
document.getElementById('tabList').onclick=()=>showView('list');
document.getElementById('tabLoy').onclick=()=>showView('loy');
if(location.hash==='#hospitals')showView('list');
if(location.hash==='#loykrathong'||window.START_VIEW==='loy')showView('loy');
```

---

## 7. หน้าแชร์สำหรับ LINE / Facebook (`source/assemble.py`)

**หลักสำคัญ**
- LINE ไม่อ่านส่วน `#...` ของลิงก์ และจะตามหน้า redirect ไปอ่านหน้าปลายทาง ดังนั้นหน้าแชร์ต้องเป็น**สำเนาเต็มของหน้า** ที่มี `<title>` และ `og:*` ของงานเอง
- ใส่ `<base href="../">` เพื่อให้ไฟล์ `vendor/`, `fonts/` ที่อยู่ระดับบนโหลดได้
- LINE จำภาพตัวอย่างตาม URL ถ้าต้องแก้หัวข้อหลังจากแชร์ไปแล้ว ให้ใช้ slug ใหม่ หรือเติม `?v=2` ที่ภาพ
- ภาพตัวอย่าง (`og.jpg`) ขนาด 1200×630 ต้นแบบอยู่ที่ `source/og-card.html` (เปิดในเบราว์เซอร์แล้วจับภาพหน้าจอ)

```python
import sys
d=sys.argv[1]
app=open(d+'/app.html').read()
css=open(d+'/vendor/leaflet.css').read()
data=open(d+'/data.js').read()
body=app.replace('/*__LEAFLET_CSS__*/',css).replace('/*__DATA__*/',data)
import base64
# preview page cannot load font files, so embed them
art=body
for w in ('Regular','Bold'):
    art=art.replace('url("fonts/SaoChingcha-'+w+'.otf")','url("data:font/otf;base64,'+base64.b64encode(open(d+'/fonts/SaoChingcha-'+w+'.otf','rb').read()).decode()+'")')
art=art.replace('<!--__LEAFLET_JS__-->','<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.js"></script>')
open(d+'/artifact.html','w').write(art)
gh=body.replace('<!--__LEAFLET_JS__-->','<script src="vendor/leaflet.js"></script>')
head,rest=gh.split('\n',1)  # first line is <title>
open(d+'/index.html','w').write('<!doctype html>\n<html lang="th">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'+head+'\n'+rest.replace('<div class="wrap">','</head>\n<body>\n<div class="wrap">',1)+'\n</body>\n</html>\n')

# หน้าแชร์งานลอยกระทง: สำเนาเต็มของหน้า (ไม่ redirect) เพื่อให้ LINE/Facebook อ่านหัวข้อและภาพตัวอย่างของหน้านี้
import os
LOY_TITLE='การปฏิบัติการการแพทย์ฉุกเฉินของ กทม. ในวันลอยกระทง 2569'
LOY_DESC='ศูนย์เอราวัณ สำนักการแพทย์ กรุงเทพมหานคร · แผนที่จุด standby รถพยาบาล รถ ALS โรงพยาบาล Motorlance และ HYDROLANCE ในวันลอยกระทง 24 พ.ย. 2569'
BASE='https://chuchubankblanc.github.io/motorlance_erawan_2570/'
def og(title,desc,url,img):
    t=[('og:type','website'),('og:site_name','ศูนย์เอราวัณ สำนักการแพทย์ กรุงเทพมหานคร'),('og:title',title),('og:description',desc),('og:url',url),('og:locale','th_TH')]
    if img: t+=[('og:image',img),('og:image:width','1200'),('og:image:height','630')]
    out='<meta name="description" content="%s">\n' % desc
    out+=''.join('<meta property="%s" content="%s">\n' % kv for kv in t)
    out+='<meta name="twitter:card" content="%s">\n' % ('summary_large_image' if img else 'summary')
    return out
main=open(d+'/index.html').read()
main=main.replace(head+'\n', head+'\n'+og('Motorlance กทม.','แผนที่มอเตอร์ไซค์พยาบาลฉุกเฉิน (Motorlance) ของโรงพยาบาลในสังกัดสำนักการแพทย์ กรุงเทพมหานคร · ศูนย์เอราวัณ',BASE,None),1)
open(d+'/index.html','w').write(main)
# loy2569/ คือลิงก์หลักสำหรับแชร์ (ใหม่ LINE ยังไม่เคยจำ); loykrathong/ เก็บไว้ให้ลิงก์ที่แชร์ไปแล้วยังใช้ได้
for slug in ('loy2569','loykrathong'):
    loy=main.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<base href="../">',1)
    loy=loy.replace(head,'<title>'+LOY_TITLE+'</title>',1)
    i=loy.index('<meta name="description"'); j=loy.index('<meta name="twitter:card"'); j=loy.index('\n',j)+1
    loy=loy[:i]+og(LOY_TITLE,LOY_DESC,BASE+slug+'/',BASE+'loykrathong/og.jpg?v=2')+loy[j:]
    loy=loy.replace('</head>','<script>window.START_VIEW="loy"</script>\n</head>',1)
    os.makedirs(d+'/'+slug,exist_ok=True)
    open(d+'/'+slug+'/index.html','w').write(loy)
```

สำหรับงานใหม่ ให้แก้ 4 จุดนี้:

```python
LOY_TITLE='การปฏิบัติการการแพทย์ฉุกเฉินของ กทม. ในงาน...'
LOY_DESC='ศูนย์เอราวัณ สำนักการแพทย์ กรุงเทพมหานคร · แผนที่จุด standby ... ในวันที่ ...'
for slug in ('songkran2570',):                    # ชื่อลิงก์ใหม่
    ... BASE+'songkran2570/og.jpg?v=1' ...         # ภาพตัวอย่างของงาน
```

---

## 8. ข้อควรระวังที่พบระหว่างทำงานลอยกระทง

| ปัญหา | วิธีแก้ |
|---|---|
| tile ของ CARTO ขึ้น error เรื่อง API key | ใช้ OpenStreetMap (ถนน) และ Esri World Imagery (ดาวเทียม) แทน |
| Leaflet error `reading 'min'` ตอนสร้าง tooltip ถาวร | ใส่ `center` และ `zoom` ให้ `L.map` ตั้งแต่ตอนสร้าง |
| ไอคอนซ้อนกันเมื่อดูทั้งเมือง | class `loy-far` ย่อไอคอนเหลือ 72% และซ่อนชื่อสะพานเมื่อซูมต่ำกว่า 12.5 พร้อมปุ่มซูมโซน |
| แผนที่สูงจนดันเนื้อหาตกขอบจอ | จำกัดความสูงไว้ที่ `clamp(520px,78vh,820px)` และใช้ sticky บนจอกว้าง ส่วนจอเล็กกว่า 900px ใช้ 68vh |
| ชื่อเขตสะกดไม่ตรงกับไฟล์ GeoJSON | ไฟล์ใช้ "ราษฏร์บูรณะ" (ฏ) ไม่ใช่ "ราษฎร์บูรณะ" |
| LINE ยังขึ้นหัวข้อเดิม | ห้ามใช้หน้า redirect ให้ใช้สำเนาเต็มและ slug ใหม่ (หัวข้อ 7) |
| ลืม comma หลังอาร์เรย์ในข้อมูล | หน้าเว็บจะว่างทั้งหน้า ให้เปิด Console ในเบราว์เซอร์ดู error |
