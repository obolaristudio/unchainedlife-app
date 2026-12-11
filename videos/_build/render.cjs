const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');
(async()=>{
  const dir=process.argv[2], T=parseFloat(process.argv[3]), FPS=30;
  const b=await chromium.launch({args:['--no-sandbox','--force-color-profile=srgb']});
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  await p.goto('file://'+path.join(dir,'overlay.html'));
  await p.waitForTimeout(2500);
  await p.waitForFunction(()=>!!window.TL,null,{timeout:120000,polling:200});
  const n=Math.round(T*FPS);
  const ff=spawn('ffmpeg',['-loglevel','error','-y','-i',path.join(dir,'bg.mp4'),
    '-f','image2pipe','-framerate',String(FPS),'-i','pipe:0',
    '-filter_complex','[0:v]fps=30[b];[b][1:v]overlay=0:0:format=auto,format=yuv420p',
    '-c:v','libx264','-crf','18','-preset','veryfast','-r','30','-t',String(T),path.join(dir,'mudo.mp4')]);
  ff.stderr.on('data',d=>process.stderr.write(d));
  for(let i=0;i<n;i++){
    const t=i/FPS;
    await p.evaluate(tt=>{window.TL.seek(tt,false);},t);
    const buf=await p.screenshot({omitBackground:true,type:'png'});
    if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
    if(i%300===0) console.log('frame',i,'/',n);
  }
  ff.stdin.end();
  await new Promise(r=>ff.on('close',r));
  await b.close();
  console.log('render done');
})();
