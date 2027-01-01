import os,re,shutil,zipfile
O=os.path.dirname(os.path.abspath(__file__));os.chdir(O)
s=open("build.py",encoding="utf-8").read()
if "logo-white.svg" in s: raise SystemExit("The new theme is already applied.")

# 1. copy the logo files out of the kit
os.makedirs("images/logo",exist_ok=True)
files={"horizontal-colour.svg":"logo.svg","horizontal-white.svg":"logo-white.svg","stacked-colour.svg":"logo-stacked.svg",
       "favicon.ico":"favicon.ico","favicon-32.svg":"favicon.svg","app-icon.png":"app-icon.png"}
with zipfile.ZipFile("sky-exim-logo-kit.zip") as z:
    for src,dst in files.items():
        name=next(n for n in z.namelist() if n.split("/")[-1]==src)
        open("images/logo/"+dst,"wb").write(z.read(name))
shutil.copy("build.py","build_backup.py")

# 2. colours
colours={"0F4D38":"233B23 213a22","08291E":"172318 132616 0f1e12 19301d","17654B":"2f4a27 3d5a30 4f5f35","2A7A5D":"5d7a3a",
 "C99A2E":"DDA136 dc9f33 f2a03d","A87F22":"AC8233 a87f30","E6C36A":"f6d58a","7A5C12":"8a6420 6b5a2e",
 "F8FAF8":"F7F5EF fafaf5 fbf8f0 fdfaf1","E6EDE9":"E8E5DA","EAF1ED":"f1ecdc f3e8cc","D3E1DA":"eadfc4 e6d6ae e3d9b8 cbbd95",
 "EEF5F1":"f3ecd8 e9e4d2","47584F":"4c5a4b 4f5f47"}
for new,olds in colours.items():
    for old in olds.split(): s=re.sub("#"+old,"#"+new,s,flags=re.I); s=s.replace("%23"+old,"%23"+new)

# 3. fonts (Poppins matches the lettering in the logo)
s=s.replace("family=Bricolage+Grotesque:wght@600;800","family=Poppins:wght@600;700;800").replace("Bricolage Grotesque","Poppins")
s=s.replace("font:calc(330*var(--u))/.8 Anton","font:800 calc(270*var(--u))/.8 Poppins")

# 4. logo in header, about page, footer and browser tab
def rep(a,b,what):
    global s
    if a in s: s=s.replace(a,b)
    else: print("Not found, change by hand:",what)
rep('src="images/logo/logo.png" alt="Sky Exim" onload','src="images/logo/logo.svg" alt="Sky Exim" onload',"header logo")
rep('<div class="badge"><img src="images/logo/logo.png"','<div class="badge"><img src="images/logo/logo-stacked.svg"',"about page logo")
rep('<footer><div><h3>Sky Exim</h3>','<footer><div><img class="flogo" src="images/logo/logo-white.svg" alt="Sky Exim">',"footer logo")
rep('<link rel="stylesheet" href="css/style.css">','<link rel="icon" href="images/logo/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="images/logo/favicon.svg"><link rel="apple-touch-icon" href="images/logo/app-icon.png"><link rel="stylesheet" href="css/style.css">',"favicon")

# 5. sizes for the wide logo
css="""
header .logo img{height:46px}header.small .logo img{height:38px}.flogo{display:block;width:220px;max-width:100%}
@media(max-width:760px){header .logo img,header.small .logo img{height:34px}}
"""
end=s.rindex("\'\'\'",0,s.index('if not os.path.exists(f"{O}/js/main.js")'))
s=s[:end]+css+s[end:]
open("build.py","w",encoding="utf-8").write(s)
print("Done. Now run: python build.py")