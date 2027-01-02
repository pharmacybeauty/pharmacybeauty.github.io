# قالب منشورات الانستا المعتمد. يحتاج خط Tajawal ومجلد /tmp/posts
import base64,io,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
R='/home/claude/pharmacybeauty.github.io/';P=R+'images/products/'
def enc(i,f='PNG'):
    b=io.BytesIO();i.save(b,f);return 'data:image/%s;base64,'%f.lower()+base64.b64encode(b.getvalue()).decode()
def trim(p):return trimi(Image.open(P+p).convert('RGB'))
def trimi(i):
    a=np.array(i).astype(int);m=a.min(2)<236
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
def lev(f,d):
    i=Image.open(P+f).convert('RGB');a=np.array(i).astype(np.float32)*255/d;return enc(trimi(Image.fromarray(np.clip(a,0,255).astype(np.uint8))))
def scene(f,t=0,b=1):
    # صورة بخلفيتها الأصلية داخل اللوحة البيضاء
    i=Image.open(P+f).convert('RGB');return enc(i.crop((0,int(i.height*t),i.width,int(i.height*b))))
full=lambda s:f'<div style="height:100%;padding:24px"><img style="height:100%;max-width:100%;border-radius:26px" src="{s}"></div>'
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
V=seg('vitaplex-vitamin-care-pack.webp');G=seg('genobiotic-spot-gen-cream.webp');VC=seg('vitaplex-color-care-pack.webp');_d=trim('c-1797609977709-kz1et4.webp');DN=[_d.crop((_d.width*k//3,0,_d.width*(k+1)//3,_d.height)) for k in range(3)]
EU=[trim(f'eudora-max-{x}-2.webp') for x in('age-perfect-foam','white-perfect-serum','white-perfect-cream')]
def solo(f,x0=0,x1=1):
    # قص مع تحويل الظل الخفيف بالأطراف للأبيض
    i=Image.open(P+f).convert('RGB');i=i.crop((int(i.width*x0),0,int(i.width*x1),i.height));a=np.array(i).astype(np.float32);k=np.clip((a.min(2,keepdims=True)-222)/18,0,1)*(a.max(2,keepdims=True)-a.min(2,keepdims=True)<10);i=Image.fromarray((a*(1-k)+255*k).astype(np.uint8))
    return trimi(i)
BM=[solo('c-1797230039549-96zhvv.webp'),solo('c-1797229933406-9dask6.webp'),solo('c-1797229741433-nkntdo.webp',.357)]
BM=[i.resize((round(i.width*700/i.height),700),3) for i in BM]
GL=solo('c-1797242481995-fbr7hp.webp');SK=solo('c-1797242668264-tg5v5n.webp')
def _gr(L,H):
    return '<div style="display:flex;direction:ltr;justify-content:center;gap:20px;margin-bottom:10px">'+''.join(f'<div style="width:{w+40}px"><div style="height:{H}px;display:flex;align-items:flex-end;justify-content:center"><img style="max-width:100%;max-height:100%" src="{enc(i)}"></div><div dir=rtl style="font-size:34px;font-weight:800;color:#2a1216;margin-top:8px;white-space:nowrap">{n}</div></div>' for i,n,p,w in L)+'</div>'
_bp=lambda n,p:f'<div style="line-height:1.15">{n}<div style="font-size:40px;color:#8a5a1f">{p}</div></div>'
POSTS=[
('22-bms','بكج عناية الشتا','5 قطع سوا، لليد والقدم والجسم','<div style="padding-top:22px">'+_gr([(BM[0],'كريم اليد','7,000',218),(BM[1],'كريم القدم','7,000',218),(BM[2],'لوشن الجسم','8,000',218)],365)+_gr([(GL,'كفوف السيليكون','3,000',300),(SK,'جواريب السيليكون','2,000',300)],215)+'</div>','25,000','27,000'),
('1-eudora-pack','بكج ايدورا ماكس','للتصبغات وتوحيد لون البشرة',row(list(zip(EU,['غسول','سيروم','كريم'])),[1,1,.62]),'67,000','72,000'),
('2-brush-offer','عرض فرش المكياج','سيتين بسعر أقل',kits,'18,000','20,000'),
('3-vitaplex-pack','بكج فيتابلكس','للشعر الجاف والعادي',row(list(zip(V,['شامبو','بلسم','بخاخ']))),'22,000','26,000'),
('4-sunscreen-beige','واقي شمس فيتالاير','فيتامين C بلون، '+L%'SPF 50+',two([(cut('vitalayer-vitamin-c-light-beige-set.webp',.765),dot('#d6c6a6')+'بيج فاتح'),(cut('vitalayer-vitamin-c-natural-beige-set.webp',.75),dot('#d2b48c')+'بيج طبيعي')]),'10,000',''),
('5-golden-maxi','عطر شعر الكافيار',L%'Golden Maxi'+'، 200 مل',one(T('golden-maxi-caviar-hair-perfume.webp'),'يعطر الشعر ويحميه من الحرارة'),'10,000',''),
('6-genobiotic','كريم جينوبايوتك','للتصبغات والبقع الداكنة',row(list(zip(G,['','ليلي','نهاري']))),'20,000',''),
('8-travel-brushes','سيت فرش للسفر','10 قطع للوجه والعيون','<img style="width:100%;height:100%;object-fit:cover" src="'+enc(Image.open(P+'beauty-trends-travel-brush-kit.webp').convert('RGB'))+'">','10,000',''),
('9-tasmeem','عطر تصميم','عطر رجالي شرقي خشبي، 100 مل',one(T('c-1797245377405-14axpd.webp'),'رمال الخليج'),'30,000',''),
('10-vitamin-c-serum','سيروم فيتامين C','فيتالاير، 30 مل',one(T('c-1797198488207-ewifae.webp'),'لنضارة وتوحيد لون البشرة'),'15,000','18,000'),
('11-vitaplex-color','بكج فيتابلكس كولور كير','للشعر المصبوغ',row(list(zip(VC,['شامبو','بلسم','بخاخ']))),'22,000','26,000'),
('12-helzi-cream','كريم الكولاجين حلزي','لجميع أنواع البشرة',one(T('c-1797236794724-w4prdg.webp'),'ترطيب لحد 24 ساعة'),'15,000',''),
('13-velvet-palette','باليت ظلال هانتين','15 لون، مطفي ولامع',one(T('c-1797258552368-od96n2.webp'),'مع مرآة'),'12,000',''),
('14-elizavecca','مجموعة إليزافيكا','للشعر الجاف والتالف',one(lev('elizavecca-cer100-original.webp',232),'شامبو + بلسم، 500 مل لكل واحد'),'16,000',''),
('15-anfas','عطر أنفاس','منعش للجنسين، 100 مل',one(T('c-1797245604446-j3lmp4.webp'),'رمال الخليج'),'25,000',''),
('16-foundation','كريم أساس هانتين','5 درجات، 30 مل',one(T('c-1797260398692-1aivwu.webp')).replace('class=o','class=o style="height:800px"'),'12,000',''),
('17-marshmallow','عطر مارشميلو بلاش','نسائي حلو وناعم، 100 مل',one(T('c-1797247976297-fcjija.webp'),'فراولة ومارشميلو وفانيليا'),'16,000',''),
('18-loose-powder','بودرة تثبيت هانتين','6 درجات، لوس باودر',one(lev('c-1797258038733-lm4bye.webp',238)).replace('class=o','class=o style="height:800px"'),'7,000',''),
('s14-mascara','ماسكارا لافوو','دبل شارم، بفرشتين',one(T('c-1797257272404-g93ar9.webp'),'تطويل وتكثيف'),'10,000',''),
('s15-bahja','عطر بهجة','للجنسين، 100 مل',one(T('c-1797245912744-vyjaxa.webp'),'ورد وعنبر وفانيليا'),'15,000',''),
('s16-brow','جل تثبيت الحواجب','ديفاكتو، شفاف',one(T('c-1797233767438-x3pg34.webp'),'بزيت الأفوكادو وجوز الهند'),'6,000',''),
('s17-black-oud','عطر بلاك عود','رمال الخليج، 100 مل',one(T('c-1797246517586-hoo7b5.webp'),'شرقي خشبي للشتا والمناسبات'),'22,000',''),
('20-brow-tint','تاتو حواجب هانتين','5 درجات، مع فرشاة',full(scene('c-1797375447718-82nroq.webp')),'5,000',''),
('21-lavoo-lips','حمرة لافوو السائلة','مطفية، 12 درجة',full(scene('c-1797265101015-ar2sbe.webp',.1,.95)),'5,000',''),
('s18-callista','ماسكارا كاليستا','تكثيف وتطويل، 12 مل',one(T('callista-extend-volume-white.webp'),L%'Extend Volume 4×1'),'10,000',''),
('s1-foam-c','غسول فيتامين C','فيتالاير، بفرشاة سيليكون',one(T('c-1797201582767-p0ca6x.webp'),'لجميع أنواع البشرة'),'8,000',''),
('s2-silky-splash','سبلاش سيلكي تاتش','للجسم، 200 مل',one(T('c-1797231632170-7seco6.webp'),'زهور وفواكه وعنبر'),'7,000',''),
('s3-blusher-stick','بلاشر ستيك هانتين','4 درجات للخدود والشفاه',one(lev('c-1797268685888-lhlz1o.webp',236)).replace('class=o','class=o style="height:800px"'),'10,000',''),
('19-idea','عطر أيديا','نسائي زهري منعش، 100 مل',one(T('c-1797246049343-k8wloj.webp'),'رمال الخليج'),'18,000',''),
('s5-keratin','سيروم الكيراتين للشعر','سيريتا بيوتي',one(T('c-1797233615966-v9krvx.webp'),'كيراتين وفيتامين E وزيت الأرغان'),'12,000',''),
('s6-body-wash','غسول الجسم الدانة','3 روائح، 500 مل',row(list(zip(DN,['أناناس','ليلك','زهرة البرتقال']))),'10,000',''),
('s7-fulica','شامبو فوليكا','لتساقط الشعر، 200 مل',one(T('c-1797486607980-6ib5we.webp'),'للرجال والنساء'),'6,000',''),
('s8-body-spray','بخاخ حبوب الجسم','فيتالاير أكتيفيت، 120 مل',one(T('vitalayer-activit-acne-body-spray.webp'),'للظهر والصدر والأكتاف'),'10,000',''),
('s9-vintage','عطر فينتج توباكو','للجنسين، 100 مل + عبوة سفر 10 مل',one(T('c-1797246426217-okajpr.webp'),'تبغ وكراميل وفانيلا'),'25,000',''),
('s10-hydravit','جل كريم هيدرافيت','فيتالاير، لجميع أنواع البشرة',one(T('c-1797197517980-vygxl3.webp'),'ترطيب خفيف بدون دهون'),'10,000','15,000'),
('s11-tatera','تعطيرة إماراتي','معطر للجو والمفارش',one(T('tatera-emirati-set.webp'),'3 قطع، 500 مل لكل قطعة'),'12,000',''),
('s12-musk-rose','مخمرية مسك مع الورد','للشعر والجسم، 40 مل',one(T('c-1797251742609-lnpo22.webp'),'الدانة للعطور'),'8,000',''),
('s13-gloves','كفوف السيليكون','لترطيب اليدين',one(T('c-1797242481995-fbr7hp.webp'),'تنغسل وتستعمل أكثر من مرة'),'3,000','')]
def page(x):
    # بدون سعر على الصورة (قرار علي 2-1-2027)
    n,h,s,body,pr,old=x
    return f'''<html dir=rtl><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#f8f1e7;font-family:Tajawal;color:#5a1626;text-align:center;position:relative}}
body::before{{content:'';position:absolute;inset:28px;border:3px solid #c09048;border-radius:44px}}
h1{{position:absolute;top:58px;width:100%;font-size:68px;font-weight:800;line-height:1.1;white-space:nowrap}}.s{{position:absolute;top:138px;width:100%;font-size:36px;font-weight:500;color:#8a5a1f}}
.g{{position:absolute;top:198px;left:60px;right:60px;height:910px;background:#fff;border-radius:40px;overflow:hidden;display:flex;align-items:center}}.g>*{{width:100%;flex:none}}
.o{{height:690px;padding:36px 36px 10px}}.o img{{width:100%;height:100%;object-fit:contain}}.cap{{font-size:44px;font-weight:800;color:#2a1216;margin-top:14px}}
.t{{display:grid;grid-template-columns:1fr 1fr;height:100%;gap:18px;padding:34px 26px 0}}.t img{{width:100%;height:640px;object-fit:contain}}.t span{{display:block;font-size:44px;font-weight:800;color:#2a1216;margin-top:20px}}
.pr{{position:absolute;top:1022px;width:100%;display:flex;justify-content:center;align-items:baseline;gap:14px}}.pr b{{font-size:84px;font-weight:800;line-height:1}}.pr i{{font-style:normal;font-size:40px;font-weight:700}}.pr s{{font-size:44px;color:#a58f82;margin-right:16px}}
.ft{{position:absolute;bottom:52px;left:90px;right:90px;height:158px;background:#5a1626;color:#fff;border-radius:46px;padding-top:28px;font-size:39px;font-weight:700;line-height:1.35}}.ft em{{font-style:normal;color:#f3cf85}}</style>
<h1>{h}</h1><div class=s>{s}</div><div class=g>{body}</div><div class=ft><div>المتجر: {L%'pharmacybeauty.github.io'}</div><em>واتساب {L%'07838446738'} | توصيل لكل المحافظات</em></div>'''
def story(x):
    # نفس المنشور على قياس 1080x1920، بعيد عن أزرار الانستا فوق وتحت
    h=page(x);a,b=h.split('</style>',1)
    a=a.replace('height:1350px','height:1920px').replace("body::before{","main{position:absolute;top:270px;left:0;width:1080px;height:1350px}main::before{").replace('height:910px;background:#fff','height:810px;background:#fff') # فراغ جوا اللوحة لملصق الرابط
    return a+'</style><main>'+b.replace('</html>','')+'</main></html>'
if __name__=='__main__':
  import sys
  only=sys.argv[1:]
  with sync_playwright() as pw:
    br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=br.new_page()
    for x in POSTS:
        if only and x[0] not in only:continue
        for kind,hh,f in(('',1350,page),('story-',1920,story)):
            if kind=='' and x[0][0]=='s':continue
            g.set_viewport_size({'width':1080,'height':hh});g.set_content(f(x));g.wait_for_timeout(300)
            w=g.evaluate("document.querySelector('h1').scrollWidth")
            if w>1080:print('WIDE',x[0],w)
            Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(f'/tmp/posts/{kind}{x[0]}.jpg',quality=92)
