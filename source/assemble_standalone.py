# สร้างเว็บแผนที่จุด standby แบบหน้าเดียว (ไม่มีแผนที่ Motorlance หลัก) สำหรับ repo งานเฉพาะวัน
# ใช้: python3 source/assemble_standalone.py <work ที่ผ่าน assemble.py แล้ว> <โฟลเดอร์ repo ปลายทาง> <BASE_URL> <หัวข้อแชร์> <คำบรรยายแชร์>
import sys, os, shutil, re
work, out, base, title, desc = sys.argv[1:6]
page = open(work+'/index.html').read()
page = re.sub(r'<title>[^<]*</title>', '<title>'+title+'</title>', page, count=1)
i = page.index('<meta name="description"'); j = page.index('\n', page.index('<meta name="twitter:card"'))+1
t = [('og:type','website'),('og:site_name','ศูนย์เอราวัณ สำนักการแพทย์ กรุงเทพมหานคร'),('og:title',title),('og:description',desc),
     ('og:url',base),('og:locale','th_TH'),('og:image',base+'og.jpg?v=1'),('og:image:width','1200'),('og:image:height','630')]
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
