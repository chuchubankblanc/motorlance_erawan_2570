# สร้างเว็บแผนที่จุด standby แบบหน้าเดียว (ไม่มีแผนที่ Motorlance หลัก) สำหรับ repo งานเฉพาะวัน
# ใช้: python3 source/assemble_standalone.py <work ที่ผ่าน assemble.py แล้ว> <โฟลเดอร์ repo ปลายทาง> <BASE_URL> <หัวข้อแชร์> <คำบรรยายแชร์>
import sys, os, shutil, re
work, out, base, title, desc = sys.argv[1:6]
page = open(work+'/index.html').read()
page = re.sub(r'<title>[^<]*</title>', '<title>'+title+'</title>', page, count=1)
i = page.index('<meta name="description"'); j = page.index('\n', page.index('<meta name="twitter:card"'))+1
t = [('og:type','website'),('og:site_name','ศูนย์เอราวัณ สำนักการแพทย์ กรุงเทพมหานคร'),('og:title',title),('og:description',desc),
     ('og:url',base),('og:locale','th_TH'),('og:image',base+'og.jpg?v=2'),('og:image:width','1200'),('og:image:height','630')]
meta = '<meta name="description" content="%s">\n' % desc + ''.join('<meta property="%s" content="%s">\n' % kv for kv in t) + '<meta name="twitter:card" content="summary_large_image">\n'
page = page[:i] + meta + page[j:]
# config.js แก้ได้ในหน้าเว็บ GitHub (ลิงก์ Google Sheet, หัวข้อเริ่มต้น) โดยไม่ต้อง build ใหม่
page = page.replace('</head>', '<script src="config.js"></script>\n</head>', 1)
os.makedirs(out, exist_ok=True)
open(out+'/index.html', 'w').write(page)
for d in ('vendor', 'fonts'):
    if os.path.exists(out+'/'+d): shutil.rmtree(out+'/'+d)
    shutil.copytree(work+'/'+d, out+'/'+d)
print('ok', out)
# หน้าตัวอย่าง (ข้อมูลจำลอง) ถ้ามี demo/demo.js: สำเนาหน้า + โหลด demo.js ทับ config และไม่ให้ search engine เก็บ
if os.path.exists(out+'/demo/demo.js'):
    d = page.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../">\n<meta name="robots" content="noindex">', 1)
    d = re.sub(r'<title>', '<title>ตัวอย่าง · ', d, count=1)
    d = d.replace('<script src="config.js"></script>', '<script src="config.js"></script>\n<script src="demo/demo.js"></script>', 1)
    d = d.replace('content="'+base+'"', 'content="'+base+'demo/"')
    open(out+'/demo/index.html', 'w').write(d)
    print('ok demo')
