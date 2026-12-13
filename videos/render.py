import sys,subprocess,asyncio,os
from playwright.async_api import async_playwright
d=sys.argv[1]; T=90.0; FPS=30
N=int(T*FPS)
OUT=f'{d}/work/ov.webm'
SETUP="""
(t)=>{
  document.querySelectorAll('.clip').forEach(e=>{
    const s=parseFloat(e.dataset.start||0), du=parseFloat(e.dataset.duration||0);
    e.style.visibility=(t>=s-0.001 && t<s+du)?'visible':'hidden';
  });
  window.__tl.seek(t);
}
"""
async def main():
    p=await async_playwright().start()
    b=await p.chromium.launch(args=['--no-sandbox','--force-color-profile=srgb','--disable-lcd-text'])
    pg=await b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
    await pg.goto('file://'+os.path.abspath(f'{d}/hf/index.html'))
    await pg.wait_for_function("()=>window.__tl!==undefined")
    await pg.wait_for_timeout(1200)
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-i','-',
        '-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','30','-row-mt','1','-cpu-used','5','-threads','4',OUT],
        stdin=subprocess.PIPE)
    fn=await pg.evaluate_handle(f"()=>({SETUP})")
    for i in range(N):
        await pg.evaluate("(f)=>f(arguments_t)", None) if False else None
        await pg.evaluate(f"({SETUP})({i/FPS:.4f})")
        png=await pg.screenshot(omit_background=True,type='png')
        ff.stdin.write(png)
        if i%300==0: print(d,i,'/',N,flush=True)
    ff.stdin.close(); ff.wait()
    await b.close(); await p.stop()
    print(d,'overlay ok',os.path.getsize(OUT))
asyncio.run(main())
