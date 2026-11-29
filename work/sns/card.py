from PIL import Image, ImageDraw, ImageFont, ImageFilter
FD='fonts/'
W=H=1080
INK=(7,11,24); WHITE=(255,255,255); MUTED=(150,165,200); CYAN=(64,224,255)
ATTR={'赤':(255,70,85),'緑':(40,220,130),'青':(60,140,255),'黒':(170,110,255),'白':(255,225,140)}
STYLE={'AT':'アタッカー','DF':'ディフェンダー','GT':'ゲッター','SC':'スタイル変化'}
# tier gradients (top, bottom)
TIERC={'SS':((255,230,90),(255,60,140)),'S+':((255,200,80),(255,110,40)),'S':((90,255,200),(40,150,255)),
       'S-':((120,230,255),(80,110,255)),'A':((210,140,255),(120,80,255)),'A-':((160,190,255),(110,120,230)),
       'B':((170,200,220),(110,140,170)),'C':((150,160,175),(100,110,125))}
def dela(s): return ImageFont.truetype(FD+'DelaGothicOne-Regular.ttf',s)
def noto(s,w='Bold'):
    f=ImageFont.truetype(FD+'NotoSansJP.ttf',s); f.set_variation_by_name(w); return f
def tier(x): return 'SS' if x>=9.5 else 'S+' if x>=9 else 'S' if x>=8.5 else 'S-' if x>=8 else 'A' if x>=7 else 'A-' if x>=6 else 'B' if x>=5 else 'C'
def wrap(d,text,font,maxw):
    lines=[];cur=''
    for ch in text:
        if d.textlength(cur+ch,font=font)>maxw and cur:
            if ch in '、。）」！？ー': cur+=ch; continue
            lines.append(cur);cur=ch
        else: cur+=ch
    if cur: lines.append(cur)
    return lines
def vgrad(w,h,c1,c2):
    g=Image.new('RGB',(w,h)); d=ImageDraw.Draw(g)
    for y in range(h):
        t=y/max(1,h-1); d.line([(0,y),(w,y)],fill=tuple(int(c1[i]*(1-t)+c2[i]*t) for i in range(3)))
    return g
def hgrad(w,h,c1,c2):
    return vgrad(h,w,c1,c2).rotate(90,expand=True).transpose(Image.FLIP_LEFT_RIGHT)
def grad_text(im,xy,text,font,c1,c2,glow=None,stroke=0):
    x,y=int(xy[0]),int(xy[1]); d=ImageDraw.Draw(im)
    l,t,r,b=d.textbbox((x,y),text,font=font,stroke_width=stroke)
    l,t,r,b=int(l),int(t),int(r)+1,int(b)+1; w,h=r-l,b-t
    mask=Image.new('L',im.size,0); ImageDraw.Draw(mask).text((x,y),text,font=font,fill=255)
    if glow:
        gm=mask.filter(ImageFilter.GaussianBlur(18))
        gl=Image.new('RGBA',im.size,glow+(0,)); gl.putalpha(gm.point(lambda v:int(v*0.9)))
        im.alpha_composite(gl)
    if stroke:
        ImageDraw.Draw(im).text((x,y),text,font=font,fill=INK,stroke_width=stroke,stroke_fill=INK)
    g=vgrad(w,h,c1,c2); full=Image.new('RGBA',im.size,(0,0,0,0)); full.paste(g,(l,t))
    full.putalpha(mask); im.alpha_composite(full)
def background(c,c2):
    im=vgrad(W,H,(10,14,32),(6,8,20)).convert('RGBA')
    # big diagonal color band
    band=Image.new('L',(W,H),0); bd=ImageDraw.Draw(band)
    bd.polygon([(0,520),(W,180),(W,330),(0,700)],fill=120)
    band=band.filter(ImageFilter.GaussianBlur(40))
    col=hgrad(W,H,c,c2).convert('RGBA'); col.putalpha(band); im.alpha_composite(col)
    # glow behind face
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse([30,110,640,720],fill=c+(170,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(100)))
    # fine neon lines
    d=ImageDraw.Draw(im)
    for k,(a,alpha) in enumerate([(0,60),(26,35)]):
        d.line([(0,760+a),(W,420+a)],fill=c2+(alpha,),width=2)
    # dot grid top-right
    for gx in range(760,1040,22):
        for gy in range(118,250,22): d.ellipse([gx,gy,gx+3,gy+3],fill=(255,255,255,28))
    return im
def topbar(im,label,c1,c2):
    d=ImageDraw.Draw(im)
    lg=Image.open('brand/logo-mark.png').convert('RGB').resize((64,64),Image.LANCZOS)
    lm=Image.new('L',(64,64),0); ImageDraw.Draw(lm).rounded_rectangle([0,0,63,63],14,fill=255)
    im.paste(lg,(48,33),lm); d=ImageDraw.Draw(im)
    d.text((126,38),'バウンティ大学',font=noto(38,'Black'),fill=WHITE)
    lf=noto(30,'Bold'); lw=int(d.textlength(label,font=lf))+60
    pill=hgrad(lw,58,c1,c2).convert('RGBA'); m=Image.new('L',(lw,58),0); ImageDraw.Draw(m).rounded_rectangle([0,0,lw,58],29,fill=255)
    pill.putalpha(m); im.alpha_composite(pill,(W-52-lw,36))
    ImageDraw.Draw(im).text((W-52-lw+30,42),label,font=lf,fill=INK)
def foot(im):
    d=ImageDraw.Draw(im); f1=noto(28,'Bold')
    a='bountydaigaku.com'; b='　｜　「バウンティ大学」で検索'
    tw=d.textlength(a,font=f1)+d.textlength(b,font=f1); x=(W-tw)/2
    d.text((x,H-60),a,font=f1,fill=CYAN); d.text((x+d.textlength(a,font=f1),H-60),b,font=f1,fill=MUTED)
def face_box(im,fp,x,y,S,c1,c2,r=40):
    fr=vgrad(S+28,S+28,c1,c2).convert('RGBA'); m=Image.new('L',(S+28,S+28),0); ImageDraw.Draw(m).rounded_rectangle([0,0,S+27,S+27],r+12,fill=255)
    fr.putalpha(m); im.alpha_composite(fr,(x-14,y-14))
    ImageDraw.Draw(im).rounded_rectangle([x-5,y-5,x+S+5,y+S+5],r+4,fill=INK)
    fi=Image.open(fp).convert('RGB').resize((S,S),Image.LANCZOS)
    mk=Image.new('L',(S,S),0); ImageDraw.Draw(mk).rounded_rectangle([0,0,S,S],r,fill=255)
    im.paste(fi,(x,y),mk)
ICOLOR={'赤':'red','青':'blue','緑':'green','白':'white','黒':'black'}
ISTYLE={'AT':'attacker','GT':'getter','DF':'defender'}
def chara(name,attr,style,score,comment,no,face,out,icon_style=None):
    c=ATTR[attr]; T=tier(score); t1,t2=TIERC[T]
    im=background(c,t2); topbar(im,f'今日の1キャラ  No.{no:03d}',t1,t2)
    face_box(im,face,84,150,500,c,t2)
    ist=icon_style or (style if style in ISTYLE else None)
    if ist:
        ic=Image.open(f'brand/icon-{ICOLOR[attr]}-{ISTYLE[ist]}.png').convert('RGBA'); ic=ic.resize((150,int(150*ic.height/ic.width)),Image.LANCZOS)
        sh=Image.new('RGBA',im.size,(0,0,0,0)); sm=ic.split()[3].point(lambda v:int(v*0.6))
        blk=Image.new('RGBA',ic.size,(0,0,0,255)); blk.putalpha(sm); sh.alpha_composite(blk,(484,550)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
        im.alpha_composite(ic,(476,540))
    d=ImageDraw.Draw(im)
    # right column
    cx=640; cw=380
    lab='TIER'; d.text((cx+(cw-d.textlength(lab,font=noto(30,'Black')))/2,140),lab,font=noto(30,'Black'),fill=MUTED)
    tf=dela(210 if len(T)==1 else 168)
    tx=cx+(cw-d.textlength(T,font=tf))/2
    grad_text(im,(tx,160),T,tf,t1,t2,glow=t2)
    d=ImageDraw.Draw(im)
    s=f'{score:.1f}'; sf=dela(96); sl=noto(36,'Bold')
    sw=d.textlength(s,font=sf)+d.textlength(' /10',font=sl); sx=cx+(cw-sw)/2
    d.text((sx,388),s,font=sf,fill=WHITE)
    d.text((sx+d.textlength(s,font=sf),440),' /10',font=sl,fill=t1)
    by=540
    bf=noto(30,'Bold')
    for txt,solid in ((attr+'属性',True),(STYLE[style],False)):
        bw=d.textlength(txt,font=bf)+60; bx=cx+(cw-bw)/2
        if solid: d.rounded_rectangle([bx,by,bx+bw,by+56],28,fill=c)
        else: d.rounded_rectangle([bx,by,bx+bw,by+56],28,outline=CYAN,width=3)
        d.text((bx+30,by+5),txt,font=bf,fill=INK if solid else CYAN); by+=72
    # name with gradient underline
    nf=dela(92)
    while d.textlength(name,font=nf)>W-170 and nf.size>56: nf=dela(nf.size-4)
    d.text((84,686),name,font=nf,fill=WHITE)
    nw=int(d.textlength(name,font=nf)); ul=hgrad(max(nw,200),10,c,t2).convert('RGBA'); im.alpha_composite(ul,(86,800))
    # comment glass panel with accent bar
    pan=Image.new('RGBA',(W,H),(0,0,0,0)); pd=ImageDraw.Draw(pan)
    pd.rounded_rectangle([60,832,W-60,996],24,fill=(255,255,255,18),outline=(255,255,255,40),width=2)
    im.alpha_composite(pan)
    ab=vgrad(8,130,c,t2).convert('RGBA'); im.alpha_composite(ab,(84,849))
    d=ImageDraw.Draw(im); cf=noto(34,'Medium')
    ls=wrap(d,comment,cf,W-200)
    if len(ls)>3: ls=wrap(d,comment.split('。')[0]+'。',cf,W-200)
    y=852+(3-len(ls[:3]))*24
    for l in ls[:3]: d.text((112,y),l,font=cf,fill=(232,238,255)); y+=48
    foot(im); im.convert('RGB').save(out,optimize=True)
def gacha(title,period,picks,rates,out):
    t1,t2=(64,224,255),(255,60,170)
    im=background((60,140,255),t2); topbar(im,'ガチャシミュ  新バナー対応',t1,t2)
    d=ImageDraw.Draw(im)
    nl=d.textlength('NEW',font=dela(40)); grad_text(im,((W-nl)/2,118),'NEW',dela(40),(255,230,90),(255,60,140),glow=(255,60,140))
    d=ImageDraw.Draw(im); y=184; tf=noto(54,'Black')
    tl=title if isinstance(title,list) else wrap(d,title,tf,W-140)
    for l in tl[:2]:
        d.text(((W-d.textlength(l,font=tf))/2,y),l,font=tf,fill=WHITE); y+=72
    pf=noto(32,'Bold'); d.text(((W-d.textlength(period,font=pf))/2,y+4),period,font=pf,fill=CYAN); y+=70
    n=len(picks); gap=40; S=min(270,int((W-140-gap*(n-1))/n)); x0=(W-(S*n+gap*(n-1)))//2
    for i,(nm,fp,rt,attr) in enumerate(picks):
        x=x0+i*(S+gap); c=ATTR[attr]
        face_box(im,fp,x,y+20,S,c,t2 if i==0 else c,r=32); d=ImageDraw.Draw(im)
        nf=noto(32,'Black')
        while d.textlength(nm,font=nf)>S+20 and nf.size>22: nf=noto(nf.size-2,'Black')
        d.text((x+S/2-d.textlength(nm,font=nf)/2,y+S+46),nm,font=nf,fill=WHITE)
        rf=noto(26,'Bold'); d.text((x+S/2-d.textlength(rt,font=rf)/2,y+S+90),rt,font=rf,fill=(255,230,90) if i==0 else MUTED)
    y=y+S+150; rf=noto(34,'Bold')
    d.text(((W-d.textlength(rates,font=rf))/2,y),rates,font=rf,fill=(232,238,255))
    bw=W-220; btn=hgrad(bw,96,t1,t2).convert('RGBA'); m=Image.new('L',(bw,96),0); ImageDraw.Draw(m).rounded_rectangle([0,0,bw,96],48,fill=255)
    btn.putalpha(m); im.alpha_composite(btn,(110,H-200))
    d=ImageDraw.Draw(im); t='何連で出るか、先に試してみよう'; bf=noto(40,'Black')
    d.text(((W-d.textlength(t,font=bf))/2,H-182),t,font=bf,fill=INK)
    foot(im); im.convert('RGB').save(out,optimize=True)
