import base64,sys
micr=sys.argv[1] if len(sys.argv)>1 else '3.19'
t=open('src/template.html').read()
f=base64.b64encode(open('font-license/GnuMICR.ttf','rb').read()).decode()
open('check-printer.html','w').write(t.replace('__FONT__',f).replace('__MICRTOP__',micr))
