# قالب منشورات الانستا المعتمد. يحتاج خط Tajawal ومجلد /tmp/posts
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
T=lambda f:enc(trim(f))
one=lambda s,cap='':f'<div class=o><img src="{s}"></div>'+(f'<div class=cap>{cap}</div>' if cap else '')
two=lambda L:'<div class=t>'+''.join(f'<div><img src="{s}"><span>{n}</span></div>' for s,n in L)+'</div>'
def cut(f,w):
    i=trim(f);return enc(i.crop((0,0,int(i.width*w),i.height)))
dot=lambda c:f'<u style="display:inline-block;width:44px;height:44px;border-radius:50%;background:{c};vertical-align:-8px;margin-left:12px"></u>'
kits='<div style="height:690px;overflow:hidden"><img style="width:960px;margin-top:-118px" src="'+enc(Image.open(P+'brush-kits-offer.webp').convert('RGB'))+'"></div><div style="display:flex;direction:ltr;font-size:44px;font-weight:800;color:#2a1216;margin-top:24px"><span dir=rtl style="flex:1">10 قطع للسفر</span><span dir=rtl style="flex:1">4 فرش + إسفنجتين</span></div>'
def half(l):return enc(Image.open(P+'brush-kits-offer.webp').convert('RGB').crop((30,170,480,832) if l==0 else (500,170,970,832)))
def seg(f,mg=3):
    i=trim(f);a=np.array(i).min(2)<225;c=a[:int(i.height*.97)].sum(0)>3;r=[];st=None
    for x,v in enumerate(list(c)+[False]):
        if v and st is None:st=x
        if not v and st is not None:
            if x-st>40:r.append((st,x))
            st=None
    print(f,i.size,r);e=[0]+[(r[k][1]+r[k+1][0])//2 for k in range(len(r)-1)]+[i.width]
    return [i.crop((e[k],0,e[k+1],i.height)) for k in range(len(r))]
def row(items,fac=None,W=900,HH=625):
    fac=fac or [1]*len(items);w=[i.width*f for (i,_),f in zip(items,fac)];h=[i.height*f for (i,_),f in zip(items,fac)];gap=14;k=min((W-gap*(len(items)-1))/sum(w),HH/max(h))
    return '<div style="display:flex;direction:ltr;justify-content:center;align-items:flex-end;gap:14px;height:800px;padding-bottom:'+f'{max(36,(800-max(h)*k-82)/2):.0f}'+'px">'+''.join(f'<div style="width:{a*k:.0f}px"><img style="width:100%;display:block" src="{enc(i)}"><div dir=rtl style="height:60px;margin:22px -40px 0;font-size:44px;font-weight:800;color:#2a1216">{n}</div></div>' for (i,n),a in zip(items,w))+'</div>'
V=seg('vitaplex-vitamin-care-pack.webp');G=seg('genobiotic-spot-gen-cream.webp')
EU=[trim(f'eudora-max-{x}-2.webp') for x in('age-perfect-foam','white-perfect-serum','white-perfect-cream')]
POSTS=[
('1-eudora-pack','بكج يودورا ماكس','للتصبغات وتوحيد لون البشرة',row(list(zip(EU,['غسول','سيروم','كريم'])),[1,1,.62]),'67,000','72,000'),
('2-brush-offer','عرض فرش المكياج','سيتين بسعر أقل',kits,'18,000','20,000'),
('3-vitaplex-pack','بكج فيتابلكس','للشعر الجاف والعادي',row(list(zip(V,['شامبو','بلسم','بخاخ']))),'22,000','26,000'),
('4-sunscreen-beige','واقي شمس فيتالاير','فيتامين C بلون، '+L%'SPF 50+',two([(cut('vitalayer-vitamin-c-light-beige-set.webp',.765),dot('#d6c6a6')+'بيج فاتح'),(cut('vitalayer-vitamin-c-natural-beige-set.webp',.75),dot('#d2b48c')+'بيج طبيعي')]),'10,000',''),
('5-golden-maxi','عطر شعر الكافيار',L%'Golden Maxi'+'، 200 مل',one(T('golden-maxi-caviar-hair-perfume.webp'),'يعطر الشعر ويحميه من الحرارة'),'10,000',''),
('6-genobiotic','كريم جينوبايوتك','للتصبغات والبقع الداكنة',row(list(zip(G,['','ليلي','نهاري']))),'20,000','')]
def page(x):
    n,h,s,body,pr,old=x
    return f'''<html dir=rtl><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#f8f1e7;font-family:Tajawal;color:#5a1626;text-align:center;position:relative}}
body::before{{content:'';position:absolute;inset:28px;border:3px solid #c09048;border-radius:44px}}
h1{{position:absolute;top:58px;width:100%;font-size:68px;font-weight:800;line-height:1.1;white-space:nowrap}}.s{{position:absolute;top:138px;width:100%;font-size:36px;font-weight:500;color:#8a5a1f}}
.g{{position:absolute;top:198px;left:60px;right:60px;height:800px;background:#fff;border-radius:40px;overflow:hidden}}
.o{{height:690px;padding:36px 36px 10px}}.o img{{width:100%;height:100%;object-fit:contain}}.cap{{font-size:44px;font-weight:800;color:#2a1216;margin-top:14px}}
.t{{display:grid;grid-template-columns:1fr 1fr;height:100%;gap:18px;padding:34px 26px 0}}.t img{{width:100%;height:640px;object-fit:contain}}.t span{{display:block;font-size:44px;font-weight:800;color:#2a1216;margin-top:20px}}
.pr{{position:absolute;top:1022px;width:100%;display:flex;justify-content:center;align-items:baseline;gap:14px}}.pr b{{font-size:84px;font-weight:800;line-height:1}}.pr i{{font-style:normal;font-size:40px;font-weight:700}}.pr s{{font-size:44px;color:#a58f82;margin-right:16px}}
.ft{{position:absolute;bottom:52px;left:90px;right:90px;height:158px;background:#5a1626;color:#fff;border-radius:46px;padding-top:28px;font-size:39px;font-weight:700;line-height:1.35}}.ft em{{font-style:normal;color:#f3cf85}}</style>
<h1>{h}</h1><div class=s>{s}</div><div class=g>{body}</div><div class=pr><b>{pr}</b><i>دينار</i>{f'<s>{old}</s>' if old else ''}</div><div class=ft><div>المتجر: {L%'pharmacybeauty.github.io'}</div><em>واتساب {L%'07838446738'} | توصيل لكل المحافظات</em></div>'''
with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page(viewport={'width':1080,'height':1350});k=Image.new('RGB',(1640,1380),'white')
    for i,x in enumerate(POSTS):
        g.set_content(page(x));g.wait_for_timeout(400);im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');im.save(f'/tmp/posts/{x[0]}.jpg',quality=94);im.thumbnail((530,670),3);k.paste(im,(i%3*548,i//3*690))
    k.save('/tmp/posts/overview.png')
