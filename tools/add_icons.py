# 全ページの <head> に、アイコン(iPhoneのホーム画面用 ほか)の指定を入れる。何度実行しても同じ結果になる。
# 週次で index.html を書き直したあとも、これを実行する。アイコンの画像は tools/make_icon.py で作る。
import glob,re
TAGS=('<!--icons--><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">'
      '<link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="manifest" href="manifest.webmanifest">'
      '<meta name="apple-mobile-web-app-title" content="AIマップ"><meta name="theme-color" content="#f3f6f8"><!--/icons-->')
for p in sorted(glob.glob('docs/*.html')):
    s=open(p).read()
    s=re.sub(r'<!--icons-->.*?<!--/icons-->','',s,flags=re.S)
    i=s.find('</head>'); assert i>0,p
    open(p,'w').write(s[:i]+TAGS+s[i:])
print('ok')
