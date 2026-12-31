// Retakes the two screenshots on slide 13. Usage: NODE_PATH=$(npm root -g) node shots.js ../kasauti
// The guard runs live, with the model named in example.json: start it first with  python -m kasauti serve --with sarvam
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const ex=JSON.parse(fs.readFileSync('example.json')),b=await chromium.launch();
const p=await b.newPage({viewport:{width:1280,height:1000},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(process.argv[2],'docs/index.html')+'#scorecard');await p.waitForTimeout(800);
await p.locator('.stone').screenshot({path:'assets/image-4-1.png'});
await p.goto('http://localhost:8027/#guard');await p.waitForTimeout(800);
await p.fill('#gq',ex.question);await p.fill('#ga',ex.reply);await p.click('#go');
await p.waitForFunction(()=>/user reads|person reads|passed|note/i.test(document.querySelector('#gout').innerText)&&!document.querySelector('#go').disabled,null,{timeout:90000});
await p.waitForTimeout(500);await p.locator('.guard').screenshot({path:'assets/image-4-3.png'});
console.log(await p.innerText('#gout'),'|',await p.innerText('#gnote'));await b.close()})()
