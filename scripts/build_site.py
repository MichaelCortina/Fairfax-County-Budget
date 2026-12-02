"""Builds both pages into site/. Run: python3 scripts/build_site.py"""
import re,json,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'data'))
subprocess.run([sys.executable,str(ROOT/'scripts'/'build_general_fund.py')],check=True)
from capital import *
def nav(page):
    secs=[('#by-year','By year'),('#by-department' if page=='gf' else '#by-category','By department' if page=='gf' else 'By category'),('#compare','Compare'),('#documents','Budget documents')]
    return ('<nav><div class="wrap"><a class="brand" href="index.html">Fairfax Budget Trends</a>'
      f'<div class="pages" aria-label="Budget"><a href="index.html"{" aria-current=\"page\"" if page=="gf" else ""}>General Fund</a><a href="capital.html"{" aria-current=\"page\"" if page=="cap" else ""}>Capital budget</a></div><span class="sp"></span>'
      +''.join(f'<a class="l" href="{h}">{l}</a>' for h,l in secs)+'</div></nav>')
gf=(ROOT/'site'/'index.html').read_text().replace('/*NAV*/',nav('gf'))
(ROOT/'site'/'index.html').write_text(gf)
css=re.search(r'<style>.*?</style>',(ROOT/'src'/'general_fund.template.html').read_text(),re.S).group(0)
css=css.replace('#dfig{min-height:300px}','#dfig{min-height:300px}')
Y=list(range(2018,2028))
F="https://www.fairfaxcounty.gov/budget/sites/budget/files/Assets/"
gfd=json.loads(re.search(r'const DATA=(\{.*?\});\n',gf,re.S).group(1))
d={"Y":Y,"EX":[EX[y] for y in Y],"SRC":[SRC[y] for y in Y],"SUM":[SUM[y] for y in Y],"SB":[SBOND[y] for y in Y],"CPO":{y:F+CPO[y] for y in Y},"DOCS":gfd["DOCS"]}
c=(ROOT/'src'/'capital.template.html').read_text().replace('/*CSS*/',css).replace('/*NAV*/',nav('cap')).replace('/*DATA*/null',json.dumps(d,separators=(',',':')))
(ROOT/'site'/'capital.html').write_text(c)
print('Built site/index.html and site/capital.html')
