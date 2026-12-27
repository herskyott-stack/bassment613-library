import subprocess,sys,base64
from playwright.sync_api import sync_playwright
BAR=60/140*4
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file:///'+sys.argv[1]+'/page.html'); g.evaluate("Promise.all([document.fonts.load('50px Anton'),document.fonts.load('600 50px Inter')])")
    grab=lambda js,q:base64.b64decode(g.evaluate(f"(()=>{{{js};return c.toDataURL('image/jpeg',{q}).split(',')[1]}})()"))
    for n,k in(('pack',6),('tag',3)):
        for i in range(k): open(f'out/c-{n}-{i+1}.jpg','wb').write(grab(f"size(1350);S.{n}[{i}]()",.93))
    if len(sys.argv)>2:
        for n,bars in(('nojob',9),('build',10),('art',9)):
            for i in range(bars): open(f'out/p-{n}-{i}.jpg','wb').write(grab(f"size(1920);V.{n}({(i+.72)*BAR})",.8))
    else:
        for n,bars in(('nojob',9),('build',10),('art',9)):
            N=int(bars*BAR*30)
            f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -i out/{n}.wav -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart out/r-{n}.mp4'.split(),stdin=subprocess.PIPE)
            g.evaluate('size(1920)')
            for i in range(N): f.stdin.write(grab(f"V.{n}({i/30})",.95))
            f.stdin.close(); f.wait(); print(n,N,f.returncode)
