import base64,io,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/pharmacybeauty.github.io/';P=R+'images/products/'
def enc(i,f='PNG'):
    b=io.BytesIO();i.save(b,f);return 'data:image/%s;base64,'%f.lower()+base64.b64encode(b.getvalue()).decode()
def trim(p):
    i=Image.open(P+p).convert('RGB');a=np.array(i).astype(int);m=a.min(2)<236
    ys=np.where(m.sum(1)>3)[0];xs=np.where(m.sum(0)>3)[0];q=14
    i=i.crop((max(0,xs[0]-q),max(0,ys[0]-q),min(i.width,xs[-1]+q),min(i.height,ys[-1]+q)))
    a=np.array(i).astype(np.float32);k=np.clip((a.min(2,keepdims=True)-240)/10,0,1);return Image.fromarray((a*(1-k)+255*k).astype(np.uint8))
L='<bdi dir=ltr>%s</bdi>'
POSTS=[('1-eudora-pack','eudora-max-pack-2.webp',0,'باكيج يودورا ماكس','غسول + سيروم + كريم','67,000','72,000'),
('2-brush-offer','brush-kits-offer.webp',1,'عرض فرش المكياج','14 فرشة + إسفنجتين','18,000','20,000'),
('3-vitaplex-pack','vitaplex-vitamin-care-pack.webp',0,'باكيج فيتابلكس للشعر','شامبو + بلسم + بخاخ','22,000','26,000'),
('4-sunscreen-beige','vitalayer-vitamin-c-light-beige-set.webp',0,'واقي شمس فيتالاير','فيتامين C بلون بيج، '+L%'SPF 50+','10,000','12,000'),
('5-golden-maxi','golden-maxi-caviar-hair-perfume.webp',0,'عطر الشعر جولدن ماكسي','يعطر الشعر ويحميه من الحرارة','10,000',''),
('6-genobiotic','genobiotic-spot-gen-cream.webp',0,'كريم جينوبايوتك','للتصبغات والبقع الداكنة','20,000','')]
logo=enc(Image.open(R+'logo.webp').convert('RGBA'))
def html(x):
    n,im,full,h,sub,pr,old=x
    src=enc(Image.open(P+im).convert('RGB').crop((0,15,1000,853))) if full else enc(trim(im))
    return f'''<html dir=rtl><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#fff;font-family:Tajawal;position:relative;overflow:hidden;text-align:center}}
.im{{position:absolute;top:0;left:0;width:1080px;height:{905 if full else 890}px}}.im img{{width:100%;height:100%;object-fit:{'cover' if full else 'contain'};padding:{'0' if full else '150px 70px 50px'}}}
.lg{{position:absolute;top:36px;right:40px;height:118px}}
.pn{{position:absolute;bottom:0;left:0;right:0;height:450px;background:#5a1626;color:#fff;padding:44px 60px 0}}
h1{{font-size:76px;font-weight:800;line-height:1.1;white-space:nowrap}}.sub{{font-size:41px;font-weight:500;color:#f0d6a4;margin-top:8px}}
.pr{{margin-top:22px;display:flex;justify-content:center;align-items:baseline;gap:26px}}.pr b{{font-size:104px;font-weight:800;line-height:1;color:#f3cf85}}.pr i{{font-style:normal;font-size:42px;font-weight:700;color:#f3cf85;margin-right:-10px}}.pr s{{font-size:46px;color:#d3aeb4}}
.ft{{position:absolute;bottom:34px;left:60px;right:60px;display:flex;justify-content:space-between;font-size:33px;font-weight:500;color:#f6e7d6}}</style>
<div class=im><img src="{src}"></div><img class=lg src="{logo}"><div class=pn><h1>{h}</h1><div class=sub>{sub}</div><div class=pr><b>{pr}</b><i>دينار</i>{f'<s>{old}</s>' if old else ''}</div><div class=ft><span>واتساب {L%'07838446738'}</span><span>توصيل لكل المحافظات</span></div></div>'''
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':1080,'height':1350});k=Image.new('RGB',(1640,1380),'white')
    for i,x in enumerate(POSTS):
        g.set_content(html(x));g.wait_for_timeout(400);print(x[0],g.evaluate("[document.body.scrollHeight,document.querySelector('h1').offsetWidth,document.querySelector('.ft').getBoundingClientRect().top-document.querySelector('.pr').getBoundingClientRect().bottom]"))
        im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');im.save(f'/tmp/posts/{x[0]}.jpg',quality=92);im.thumbnail((530,670),3);k.paste(im,(i%3*548,i//3*690))
    k.save('/tmp/posts/overview.png')
