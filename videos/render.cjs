const {chromium}=require('playwright');
const {spawn}=require('child_process');
const path=require('path');
(async()=>{
  const d=process.argv[2], T=90.0, FPS=30, N=Math.round(T*FPS);
  const out=`${d}/work/ov.webm`;
  const b=await chromium.launch({args:['--no-sandbox','--force-color-profile=srgb']});
  const pg=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await pg.goto('file://'+path.resolve(`${d}/hf/index.html`));
  await pg.waitForFunction(()=>window.__tl!==undefined);
  await pg.waitForTimeout(1500);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(FPS),'-i','-',
    '-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','0','-crf','32','-row-mt','1','-cpu-used','6','-threads','4',out]);
  ff.stderr.on('data',x=>process.stderr.write(x));
  for(let i=0;i<N;i++){
    const t=i/FPS;
    await pg.evaluate((t)=>{
      document.querySelectorAll('.clip').forEach(e=>{
        const s=parseFloat(e.dataset.start||0), du=parseFloat(e.dataset.duration||0);
        e.style.visibility=(t>=s-0.001 && t<s+du)?'visible':'hidden';
      });
      window.__tl.seek(t);
    },t);
    const png=await pg.screenshot({omitBackground:true,type:'png'});
    if(!ff.stdin.write(png)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%300===0) console.log(d,i,'/',N);
  }
  ff.stdin.end();
  await new Promise(r=>ff.on('close',r));
  await b.close();
  console.log(d,'overlay ok');
})();
