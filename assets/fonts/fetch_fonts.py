import re, subprocess, os, json
keep_subsets = {'latin','latin-ext','arabic'}
out_css = []
seen = {}
for f in ['css_InstrumentSerif.css','css_Manrope.css','css_NotoKufi.css','css_PlexArabic.css']:
    txt = open(f).read()
    blocks = re.findall(r'/\* ([\w-]+) \*/\s*@font-face \{(.*?)\}', txt, re.S)
    for subset, body in blocks:
        if subset not in keep_subsets: continue
        fam = re.search(r"font-family: '([^']+)'", body).group(1)
        style = re.search(r"font-style: (\w+)", body).group(1)
        weight = re.search(r"font-weight: (\d+)", body).group(1)
        url = re.search(r"url\((https://[^)]+)\)", body).group(1)
        ur = re.search(r"unicode-range: ([^;]+);", body).group(1)
        slug = fam.lower().replace(' ','-') + '-' + style + '-' + weight + '-' + subset
        fn = slug + '.woff2'
        if not os.path.exists(fn):
            subprocess.run(['curl','-sL','-o',fn,url], check=True)
        out_css.append(f"@font-face{{font-family:'{fam}';font-style:{style};font-weight:{weight};font-display:swap;src:url(../fonts/{fn}) format('woff2');unicode-range:{ur};}}")
open('fonts.css','w').write('\n'.join(out_css))
print(len(out_css), 'faces')
