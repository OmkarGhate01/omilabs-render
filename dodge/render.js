const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
(async()=>{
 const v=process.argv[2], mode=process.argv[3]||'test';
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const p=await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:1.5});
 p.on('console',m=>{if(m.type()==='error')console.log('ERR',m.text())}); p.on('pageerror',e=>console.log('PAGEERR',e.message));
 await p.goto(`http://127.0.0.1:8765/index.html?v=${v}`); await p.waitForFunction('window.READY===true',{timeout:60000});
 await p.evaluate(()=>document.fonts.ready);
 fs.writeFileSync(`ev-${v}.json`,JSON.stringify(await p.evaluate('window.EVENTS')));
 const el=await p.$('#wrap');
 if(mode==='test'){ for(const t of (process.argv[4]||'0.5,5,14,20,26,33,39').split(',')){await p.evaluate(t=>renderAt(+t),t);await el.screenshot({path:`t-${v}-${t}.jpg`,type:'jpeg',quality:80});} await b.close(); return;}
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p',`vid-${v}.mp4`]);
 const N=40*30; const t0=Date.now();
 for(let i=0;i<N;i++){await p.evaluate(t=>renderAt(t),i/30); const buf=await el.screenshot({type:'jpeg',quality:92}); if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r)); if(i%150==0)console.log(v,i,((Date.now()-t0)/1000).toFixed(0)+'s');}
 ff.stdin.end(); await new Promise(r=>ff.on('close',r)); await b.close(); console.log('done',v);
})();
