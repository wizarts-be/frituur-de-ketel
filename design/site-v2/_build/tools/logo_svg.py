import json,re,base64,sys
from playwright.sync_api import sync_playwright
P=json.load(open('paths.json'))
clean=lambda p: re.sub(r'fill="[^"]*"','',p)
word=''.join(clean(p) for p in P['word']); ring=''.join(clean(p) for p in P['ring'])
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.set_content(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><g id="w">{word}</g></svg>')
    x,y,w,h=pg.evaluate("(()=>{const b=document.getElementById('w').getBBox();return [b.x,b.y,b.width,b.height]})()"); b.close()
O='/Users/jasperimpens/WIZARTS/frituur-ketel/design/site-v2/assets/img/'
font=base64.b64encode(open('ring-font.woff2','rb').read()).decode()
cx,cy=990,1050
arc=lambda r,top: f'M{cx-r},{cy} A{r},{r} 0 0 {1 if top else 0} {cx+r},{cy}'
style=f'<style>@font-face{{font-family:K;src:url(data:font/woff2;base64,{font}) format("woff2");font-weight:100 900}}text{{font-family:K,sans-serif;font-weight:600;font-size:92px;letter-spacing:.24em}}</style>'
open(O+'stempel.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="80 110 1820 1890" fill="currentColor" role="img" aria-label="De Ketel, Anno 2017, Gevaarlijk lekker">{style}<defs><path id="t" d="{arc(690,True)}"/><path id="b" d="{arc(770,False)}"/></defs>{ring}{word}<text><textPath href="#t" startOffset="50%" text-anchor="middle">ANNO 2017</textPath></text><text><textPath href="#b" startOffset="50%" text-anchor="middle">GEVAARLIJK LEKKER</textPath></text></svg>')
pad=10
open(O+'woordmerk.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x-pad:.0f} {y-pad:.0f} {w+2*pad:.0f} {h+2*pad:.0f}" fill="currentColor" role="img" aria-label="De Ketel">{word}</svg>')
s=1500/w; tx=1024-(x+w/2)*s; ty=1024-(y+h/2)*s
open(O+'favicon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><circle cx="1024" cy="1024" r="1024" fill="#e6b90a"/><g transform="translate({tx:.1f} {ty:.1f}) scale({s:.4f})" fill="#15120e">{word}</g></svg>')
json.dump({'word':word,'vb':[x-pad,y-pad,w+2*pad,h+2*pad]},open('word.json','w'))
print('ok',w/h)
