// Hàm vẽ dùng chung: nhân vật phi hành gia, Mặt Trăng, Trái Đất, đạo cụ. Khung 1920x1080.
const c=document.getElementById('c'),g=c.getContext('2d'),INK='#141631';
const S=Math.sin,C=Math.cos,PI=Math.PI,cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,u)=>a+(b-a)*u;
const ez=u=>{u=cl(u);return u*u*(3-2*u)},out=u=>1-Math.pow(1-cl(u),3),bk=u=>{u=cl(u);const k=1.70158;return 1+(k+1)*Math.pow(u-1,3)+k*Math.pow(u-1,2)};
const hash=(i,k=1)=>{let v=S(i*12.9898*k+78.233)*43758.5453;return v-Math.floor(v)};
function ps(f,w=6,s=INK){if(f){g.fillStyle=f;g.fill()}if(w){g.lineWidth=w;g.strokeStyle=s;g.lineJoin=g.lineCap='round';g.stroke()}}
function el(x,y,a,b,f,w=6,r=0){g.beginPath();g.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),r,0,7);ps(f,w)}
function rr(x,y,w,h,r,f,lw=6){g.beginPath();g.roundRect(x,y,w,h,r);ps(f,lw)}
function pl(p,f,w=6,close=true){g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));if(close)g.closePath();ps(f,w)}
function ln(p,s=INK,w=6){if(p.length<2)return;g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));ps(null,w,s)}
function at(x,y,s,r,fn,sy){g.save();g.translate(x,y);g.rotate(r||0);g.scale(s,sy==null?s:sy);fn();g.restore()}
function txt(s,x,y,size,col='#fff',align='center',sw=10,sc='#0a0c1f'){g.font=size+'px Cap';g.textAlign=align;g.textBaseline='middle';if(sw){g.lineWidth=sw;g.strokeStyle=sc;g.lineJoin='round';g.strokeText(s,x,y)}g.fillStyle=col;g.fillText(s,x,y)}
function tag(s,x,y,size=40,bg='#ffc94a',fg='#141631'){g.font=size+'px Cap';let w=g.measureText(s).width;rr(x-w/2-size*.55,y-size*.78,w+size*1.1,size*1.56,size*.78,bg,6);txt(s,x,y+2,size,fg,'center',0)}
function arrow(x0,y0,x1,y1,col='#ffc94a',w=14){let a=Math.atan2(y1-y0,x1-x0),h=w*2.4;ln([[x0,y0],[x1-C(a)*h*.6,y1-S(a)*h*.6]],INK,w+10);ln([[x0,y0],[x1-C(a)*h*.6,y1-S(a)*h*.6]],col,w);pl([[x1,y1],[x1-C(a-.5)*h,y1-S(a-.5)*h],[x1-C(a+.5)*h,y1-S(a+.5)*h]],col,6)}
// ---------- nền ----------
function space(t,top='#060a22',bot='#1c2257',n=160){let q=g.createLinearGradient(0,0,0,1080);q.addColorStop(0,top);q.addColorStop(1,bot);g.fillStyle=q;g.fillRect(0,0,1920,1080);
 for(let i=0;i<n;i++){let x=hash(i)*1920,y=hash(i,2)*1080,r=.8+hash(i,3)*2.4;g.globalAlpha=.35+.65*Math.abs(S(t*(.6+hash(i,4)*2)+i));g.fillStyle='#fff6dc';g.beginPath();g.arc(x,y,r,0,7);g.fill()}g.globalAlpha=1}
function ground(y,shift=0,col='#a3a7b4',dk='#7f8494'){g.beginPath();g.moveTo(-20,1100);for(let x=-20;x<=1940;x+=40)g.lineTo(x,y+S((x+shift)/310)*14+S((x+shift)/97)*5);g.lineTo(1940,1100);g.closePath();ps(col,7);
 for(let i=0;i<26;i++){let gx=((hash(i,5)*2600-shift)%2600+2600)%2600-340,gy=y+50+hash(i,6)*(1100-y-60),k=(gy-y)/(1080-y),r=20+hash(i,7)*60*(.5+k);el(gx,gy,r,r*.32,dk,5);el(gx+r*.12,gy-r*.05,r*.78,r*.2,'rgba(0,0,0,.12)',0)}
 for(let i=0;i<40;i++){let gx=((hash(i,8)*2400-shift*1.0)%2400+2400)%2400-240,gy=y+30+hash(i,9)*(1080-y);el(gx,gy,6+hash(i,1)*8,4+hash(i,1)*4,'#8d92a2',3)}}
function sun(x,y,r){let q=g.createRadialGradient(x,y,r*.3,x,y,r*3.2);q.addColorStop(0,'rgba(255,240,190,.95)');q.addColorStop(.3,'rgba(255,200,90,.35)');q.addColorStop(1,'rgba(255,170,60,0)');g.fillStyle=q;g.fillRect(x-r*3.2,y-r*3.2,r*6.4,r*6.4);el(x,y,r,r,'#fff3c2',0)}
function earth(x,y,r,t,shade=null){at(x,y,1,0,()=>{let q=g.createRadialGradient(0,0,r*.9,0,0,r*1.25);q.addColorStop(0,'rgba(120,200,255,.45)');q.addColorStop(1,'rgba(120,200,255,0)');g.fillStyle=q;g.fillRect(-r*1.3,-r*1.3,r*2.6,r*2.6);
 el(0,0,r,r,'#2f7fd6',Math.max(4,r*.04));g.save();g.beginPath();g.arc(0,0,r-2,0,7);g.clip();
 const L=[[-.5,-.35,.38,.28],[-.15,.25,.3,.45],[.45,-.3,.35,.25],[.5,.25,.2,.32],[-.75,.4,.22,.18],[0,-.8,.5,.12]];
 for(let k=-1;k<=1;k++)L.forEach((p,i)=>{let ox=((p[0]+t*.03+k*2+1)%2+2)%2-1;el((ox+k*0)*r,p[1]*r,p[2]*r,p[3]*r,i==5?'#eef6ff':'#4fb46a',0,p[0])});
 for(let i=0;i<5;i++){let ox=((hash(i,3)*2+t*.05)%2+2)%2-1;el(ox*r,(hash(i,4)-.5)*1.6*r,r*.28,r*.05,'rgba(255,255,255,.8)',0,.2)}
 if(shade!=null){g.fillStyle='rgba(6,10,34,.88)';g.beginPath();g.arc(0,0,r,PI/2,PI*1.5);g.ellipse(0,0,Math.abs(shade)*r,r,0,PI*1.5,PI/2,shade<0);g.fill()}
 g.restore();el(0,0,r,r,null,Math.max(4,r*.035))})}
function moonDisk(x,y,r){el(x,y,r,r,'#c7cad3',Math.max(4,r*.04));g.save();g.beginPath();g.arc(x,y,r-2,0,7);g.clip();[[-.3,-.2,.22],[.35,.1,.16],[-.1,.45,.13],[.2,-.5,.1],[-.6,.2,.12]].forEach(q=>el(x+q[0]*r,y+q[1]*r,q[2]*r,q[2]*r,'#a6aab6',0));g.restore()}
// ---------- nhân vật ----------
function limb(x0,y0,ang,len,w,col){let x1=x0+S(ang)*len,y1=y0+C(ang)*len;ln([[x0,y0],[x1,y1]],INK,w+12);ln([[x0,y0],[x1,y1]],col,w);return[x1,y1]}
function face(o={},t=0){let p=o.puffy||0,f=o.face||'smile',lx=(o.look||[0,0])[0],ly=(o.look||[0,0])[1];
 el(0,4,52*(1+.3*p),54*(1+.08*p),'#f2c39d',6);
 if(o.hair){g.beginPath();g.ellipse(0,-14,56*(1+.25*p),46,0,PI*1.05,PI*1.95);g.lineTo(40,-20);g.quadraticCurveTo(0,-30,-44,-18);g.closePath();ps('#3b2a22',6)}
 el(-46*(1+.3*p),22,12*(1+p),7,'#f19a8f',0);el(46*(1+.3*p),22,12*(1+p),7,'#f19a8f',0);
 let blink=(t%3.7)<.12,shut=f=='closed'||f=='sneeze'||blink;
 for(let k of[-1,1]){if(shut){ln([[k*20-12,-2],[k*20+12,-2]],INK,6)}else{el(k*20,-4,13,15,'#fff',4);el(k*20+lx*5,-2+ly*5,6,7,INK,0)}
  if(f=='worried'||f=='tired'||f=='sad')ln([[k*10,-26+(f=='tired'?4:0)],[k*30,-20-(f=='worried'?6:0)]],INK,5)}
 if(f=='o'||f=='sneeze')el(0,30,10,13,'#7a1f3d',5);else if(f=='worried'||f=='sad'){g.beginPath();g.arc(0,40,14,PI+.4,-.4);ps(null,6)}
 else if(f=='tired')ln([[-12,32],[12,32]],INK,6);else{g.beginPath();g.arc(0,20,16,.3,PI-.3);ps(null,6)}}
function astro(x,y,s,t,o={}){at(x,y,s,o.r||0,()=>{let th=o.thin||0,tall=o.tall||0,sq=o.squash||0,suit=o.suit||'#f2f4f9',A=o.arms||[.22,.22],Lg=o.legs||[-.06,.06];
 g.scale(1+.08*sq,1+tall-.1*sq);if(o.flip)g.scale(-1,1);
 if(o.helmet!==false&&!o.noPack)rr(-90,-262,180,135,28,'#c9cfdb');
 let lw=44*(1-.38*th);for(let k of[-1,1]){let e=limb(k*28,-130,Lg[k<0?0:1],106,lw,suit);rr(e[0]-30,e[1]-10,60,30,12,'#5d6378',6)}
 rr(-72,-272,144,160,44,suit);rr(-72,-160,144,22,0,'#ff8a3d',5);if(o.helmet!==false){rr(-30,-238,60,44,10,'#d6dbe6',5);el(-12,-216,6,6,'#57d68d',0);el(10,-216,6,6,'#ff5d6c',0)}
 if(o.dust){for(let i=0;i<26;i++)el(-60+hash(i)*120,-260+hash(i,2)*240,4,4,'rgba(110,112,124,'+o.dust+')',0)}
 for(let k of[-1,1]){let e=limb(k*66,-238,A[k<0?0:1]*k,96,36,suit);el(e[0],e[1],22,22,o.helmet===false?'#f2c39d':'#ff8a3d',6);if(o.hold&&k>0)o.hold(e[0],e[1])}
 at(0,-338+sq*24,1,sq*.25,()=>{if(o.helmet===false){face({...o,hair:true},t)}else{el(0,0,82,80,'#e9edf5',7);el(0,4,66,62,'#1c2c55',0);at(0,6,.98,0,()=>face(o,t));
  g.globalAlpha=.18;el(0,4,66,62,'#9fd8ff',0);g.globalAlpha=.55;el(-30,-26,18,9,'#fff',0,-.6);g.globalAlpha=1;el(0,4,66,62,null,6)}})})}
// ---------- đạo cụ ----------
function lander(x,y,s){at(x,y,s,0,()=>{for(let k of[-1,1]){ln([[k*90,-120],[k*170,0]],INK,18);ln([[k*90,-120],[k*170,0]],'#c9cfdb',8);el(k*170,0,30,10,'#c9cfdb',5)}
 rr(-120,-210,240,110,14,'#e8b440');for(let i=0;i<5;i++)ln([[-110+i*50,-205],[-100+i*50,-105]],'#b8861d',4);rr(-80,-330,160,124,26,'#e9edf5');el(0,-280,26,26,'#2a3c70',6);pl([[-24,-100],[24,-100],[36,-60],[-36,-60]],'#6c7387')})}
function dome(x,y,s,lit=1){at(x,y,s,0,()=>{g.beginPath();g.ellipse(0,0,260,170,0,PI,0);ps('#9da1ae',7);for(let i=0;i<9;i++)el(-200+i*50,-30-60*S(i/8*PI),18,9,'#878b99',3);rr(-60,-90,120,90,[40,40,0,0],'#5b6074',6);rr(-40,-70,80,70,[30,30,0,0],lit?'#ffd77a':'#33384c',0)})}
function capsule(x,y,s,r=0,flame=0,t=0){at(x,y,s,r,()=>{if(flame){pl([[-36,40],[0,40+120*flame+20*S(t*40)],[36,40]],'#ff9a3d',6);pl([[-18,40],[0,40+70*flame],[18,40]],'#fff0a8',0)}
 pl([[-60,40],[60,40],[38,-70],[-38,-70]],'#e9edf5');el(0,-12,18,18,'#2a3c70',5);rr(-62,30,124,20,8,'#5d6378',5)})}
function chute(x,y,s){at(x,y,s,0,()=>{g.beginPath();g.ellipse(0,-260,210,120,0,PI,0);g.closePath();ps('#ff8a3d',7);for(let i=-2;i<=2;i++){ln([[i*84,-262],[i*20,-80]],INK,4)}for(let i=-1;i<=1;i+=2){g.beginPath();g.ellipse(i*84,-262,42,120,0,PI,0);ps('#fff1e0',5)}})}
function thermo(x,y,v){at(x,y,1,0,()=>{rr(-34,-300,68,360,34,'#eef1f8',7);el(0,90,58,58,v>0?'#ff5a4a':'#58b6ff',7);let h=150+150*v;rr(-16,90-h-40,32,h+40,16,v>0?'#ff5a4a':'#58b6ff',0);for(let i=0;i<7;i++)ln([[20,-250+i*45],[34,-250+i*45]],INK,4)})}
function meter(x,y,w,label,frac,col,note){txt(label,x,y-44,40,'#fff','left',8);rr(x,y-20,w,42,21,'#232a55',6);if(frac>0)rr(x+4,y-16,(w-8)*cl(frac),34,17,col,0);if(note)txt(note,x+w+24,y,36,col,'left',8)}
function treadmill(x,y,s,t){at(x,y,s,0,()=>{rr(-230,-34,460,50,24,'#3a4064',6);for(let i=0;i<8;i++){let px=((i*60-t*240)%480+480)%480-230;ln([[px,-30],[px,12]],'#555d86',5)}ln([[200,-30],[230,-260]],INK,22);ln([[200,-30],[230,-260]],'#8c93b5',10);rr(180,-290,110,40,12,'#5d6378',6)})}
function bubble(x,y,r,fn){el(x-r*.9,y+r*1.05,r*.16,r*.16,'#fff',5);el(x-r*.6,y+r*.85,r*.22,r*.22,'#fff',5);el(x,y,r,r*.82,'#fff',7);g.save();g.beginPath();g.ellipse(x,y,r-6,r*.82-6,0,0,7);g.clip();fn();g.restore()}
function spine(x,y,s,gap){at(x,y,s,0,()=>{for(let i=0;i<7;i++){let yy=-i*(56+gap);rr(-44,yy-40,88,40,10,'#f4efe2',5);if(i<6)rr(-36,yy-40-gap-6,72,gap+6,8,'#69b8ff',4)}})}
