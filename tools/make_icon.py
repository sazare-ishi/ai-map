# サイトのアイコン(iPhoneのホーム画面用 ほか)を作る。5分類の色(アンダーライン)をそのまま使う。
# 実行: python3 tools/make_icon.py  → docs/apple-touch-icon.png ほか
from PIL import Image, ImageDraw, ImageFont
N=1024
BG=(243,246,248); INK=(31,42,48)
COL=[(91,143,201),(210,122,88),(63,157,134),(133,121,207),(193,154,59)]   # 調べる 作る 整理する 代わりに動く 判断
WORD='さいしょの一歩'   # サイトの名前(「AIマップ さいしょの一歩」)と同じ言葉
def jp(size):
    # 日本語の字(Noto Sans CJK JP の Bold)。index はコレクション内の JP の番号を探す
    for k in range(0,12):
        try:
            f=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',size,index=k)
            if 'JP' in ''.join(f.getname()): return f
        except Exception: pass
    return ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',size)
def master():
    im=Image.new('RGB',(N,N),BG); d=ImageDraw.Draw(im)
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',470)
    tw=d.textlength('AI',font=f); bb=d.textbbox((0,0),'AI',font=f)
    d.text(((N-tw)/2-bb[0],120-bb[1]),'AI',font=f,fill=INK)
    # サイトの名前(さいしょの一歩)。5本の色の帯の全体の幅を、この文字の幅にそろえる
    g=jp(122); t=Image.new('L',(N,300),0); ImageDraw.Draw(t).text((20,20),WORD,font=g,fill=255); ib=t.getbbox(); bb=(ib[0]-20,ib[1]-20,ib[2]-20,ib[3]-20); tw=bb[2]-bb[0]
    x0=(N-tw)/2; d.text((x0-bb[0],740-bb[1]),WORD,font=g,fill=INK)
    gap=22; w=(tw-4*gap)/5; top=600; h=44
    for i,c in enumerate(COL):
        x=x0+i*(w+gap); d.rectangle([round(x),top,round(x+w),top+h],fill=c)
    return im
if __name__=='__main__':
    im=master()
    for name,s in (('apple-touch-icon.png',180),('icon-192.png',192),('icon-512.png',512),('favicon-32.png',32)):
        im.resize((s,s),Image.LANCZOS).save('docs/'+name,optimize=True)
    im.resize((64,64),Image.LANCZOS).save('docs/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
    print('ok')
