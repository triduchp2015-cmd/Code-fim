// 14 cảnh của tập "What If You Lived on the Moon for 10 Years?". Mỗi cảnh: (t giây trong cảnh, d độ dài, sc dữ liệu cảnh).
const L=(sc,i)=>sc.lines[Math.min(i,sc.lines.length-1)].t0-sc.t0, seg=(t,a,b)=>cl((t-a)/(b-a));
function room(a='#262c5c',b='#151a3d',floor='#3a3466'){let q=g.createLinearGradient(0,0,0,1080);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,1920,1080);
 for(let i=0;i<6;i++)ln([[i*384,0],[i*384,880]],'rgba(255,255,255,.05)',4);g.fillStyle=floor;g.fillRect(0,880,1920,200);ln([[0,880],[1920,880]],INK,7)}
function walk(t,sp=6,k=.38){return{legs:[S(t*sp)*k,-S(t*sp)*k],arms:[.2-S(t*sp)*.25,.2+S(t*sp)*.25]}}
function suitcase(x,y){rr(x-12,y+4,84,62,12,'#e2445c',6);ln([[x+12,y+4],[x+12,y-8],[x+48,y-8],[x+48,y+4]],INK,7);rr(x-4,y+26,68,8,4,'#ffc94a',0)}
function puffs(x,y,age,n=9){if(age<0||age>.9)return;g.globalAlpha=1-age/.9;for(let i=0;i<n;i++){let a=PI+PI*i/(n-1),r=40+180*out(age/.9)*(.6+hash(i)*.6);el(x+C(a)*r,y+S(a)*r*.35-30*age,22*(1-age*.5),14*(1-age*.5),'#c3c6d0',4)}g.globalAlpha=1}
function card(x,y,title,val,col='#ffc94a'){rr(x-200,y-120,400,240,34,'rgba(10,14,44,.88)',6);txt(title,x,y-62,36,'#c9d2ff','center',0);txt(val,x,y+28,108,col,'center',10)}
const scenes={
hook(t,d,sc){space(t);let u=seg(t,L(sc,1)-.3,L(sc,2)+.8);
 earth(430,1360,760,t);moonDisk(1520,560,lerp(120,210,ez(u)));
 let x=lerp(640,1240,ez(u)),y=lerp(612,600,ez(u))-S(PI*ez(u))*120,s=lerp(1.05,.72,ez(u));
 astro(x,y,s,t,{r:S(t*.9)*.08*u,arms:[.3,.5],legs:u>0?[-.3+S(t*2)*.1,.25]:[-.06,.06],face:u>.1?'smile':'o',look:[1,-.4],hold:(hx,hy)=>suitcase(hx-10,hy)});
 let v=seg(t,L(sc,2)-.4,L(sc,2)+.2);if(v>0){at(960,190,lerp(.6,1,bk(v)),0,()=>{g.globalAlpha=v;txt('WHAT IF YOU LIVED ON THE MOON',0,-50,92,'#ffffff','center',14);txt('FOR 10 YEARS?',0,62,124,'#ffc94a','center',16);g.globalAlpha=1})}},
day1(t,d,sc){space(t,'#03050f','#141a40',120);earth(1680,210,70,t);ground(700);lander(1660,705,1.05);
 let dn=seg(t,.2,1.2),wk=seg(t,1.3,L(sc,1)-.2),x=lerp(1530,860,ez(wk)),y=lerp(565,700,ez(dn))+(wk>0&&wk<1?-Math.abs(S(t*6))*14:0),w=wk>0&&wk<1?walk(t):{};
 for(let i=0;i<12;i++){let fx=1490-i*60;if(fx>x+40)el(fx,710+(i%2)*18,16,6,'#6f7486',0)}
 puffs(1530,702,t-1.2,7);astro(x,y,1.05,t,{...w,flip:true,face:t>L(sc,1)?'o':'smile',look:[-1,0]});
 let a=seg(t,L(sc,1)+.2,L(sc,1)+.6)*(1-seg(t,L(sc,2)-.3,L(sc,2)));if(a>0){g.globalAlpha=a;tag('MOON GRAVITY ≈ 1/6 OF EARTH',960,230,46);g.globalAlpha=1}
 let b=seg(t,L(sc,2)-.2,L(sc,2)+.3);if(b>0){g.globalAlpha=b;card(520,300,'ON EARTH','70 kg','#ffffff');card(1400,300,'ON THE MOON',Math.round(lerp(70,12,ez(seg(t,L(sc,2)+.8,L(sc,2)+2.6))))+' kg');g.globalAlpha=1}},
hop(t,d,sc){space(t,'#03050f','#141a40',120);earth(1690,190,62,t);let sh=t*240;ground(770,sh);
 let P=1.6,big=t>L(sc,1)+.2?1:0,k=Math.floor(t/P),u=(t-k*P)/P,H=big?240:150,y=770-H*4*u*(1-u),air=u>.08&&u<.92;
 puffs(900-(t-k*P)*240,772,t-k*P,8);
 g.setLineDash([14,18]);g.lineWidth=5;g.strokeStyle='rgba(255,255,255,.35)';g.beginPath();for(let q=0;q<=1;q+=.05){let px=900-(1-q)*P*240-(u)*P*240+P*240,py=770-H*4*q*(1-q);q?g.lineTo(px-P*240,py):g.moveTo(px-P*240,py)}g.stroke();g.setLineDash([]);
 astro(900,y,1.05,t,{legs:air?[-.45,-.15]:[-.1,.1],arms:air?[1.4,1.2]:[.3,.3],squash:air?0:.25*Math.max(0,1-Math.min(u,1-u)*12),face:big&&air?'o':'smile',look:[1,-.2],r:air?.08:0});
 if(t>.5){g.globalAlpha=seg(t,.5,.9);tag('THE KANGAROO HOP',400,220,46);g.globalAlpha=1}
 if(big){g.globalAlpha=seg(t,L(sc,1)+.3,L(sc,1)+.7);tag('SLOW MOTION... FOR REAL',400,320,36,'#8fd8ff');g.globalAlpha=1}},
week1(t,d,sc){room();
 if(t<L(sc,1)){let p=ez(seg(t,.9,2.6));rr(560,140,800,700,40,'#c8a46a',10);rr(600,180,720,620,26,'#bfe3f5',6);g.save();g.beginPath();g.roundRect(600,180,720,620,26);g.clip();
  at(960,520,4.6,0,()=>face({puffy:p,hair:true,face:p>.6?'o':'smile',look:[0,0]},t));g.globalAlpha=.3;pl([[650,180],[760,180],[620,560],[600,450]],'#fff',0);g.globalAlpha=1;g.restore();return}
 let v=seg(t,L(sc,1),L(sc,1)+.4);g.globalAlpha=v;
 tag('ON EARTH',620,220,44,'#8fd8ff');tag('ON THE MOON',1300,220,44);
 astro(620,880,1.5,t,{helmet:false,face:'smile'});astro(1300,880,1.5,t,{helmet:false,puffy:1,thin:1,face:'worried'});
 for(let i=0;i<5;i++){let q=((t*.6+i/5)%1);el(470,lerp(400,800,q),12,16,'#58b6ff',4);el(1460,lerp(800,400,q),12,16,'#58b6ff',4)}
 arrow(470,420,470,780,'#58b6ff',10);arrow(1460,780,1460,420,'#58b6ff',10);
 let w=seg(t,L(sc,2),L(sc,2)+.4);if(w>0){g.globalAlpha=w;tag('PUFFY FACE',1640,380,36);tag('THINNER LEGS',1640,780,36);arrow(1520,380,1400,380,'#ffc94a',8);arrow(1520,780,1370,800,'#ffc94a',8)}g.globalAlpha=1},
dust(t,d,sc){if(t<L(sc,1)){space(t,'#0a0d26','#161c46',60);let v=seg(t,.2,.7);g.globalAlpha=v;
  for(const[x,lab,sharp]of[[560,'BEACH SAND',0],[1360,'MOON DUST',1]]){el(x,480,300,300,'#2b3160',8);g.save();g.beginPath();g.arc(x,480,296,0,7);g.clip();
   for(let i=0;i<9;i++){let cx=x-170+(i%3)*170+hash(i)*40,cy=330+Math.floor(i/3)*150+hash(i,2)*40,r=50+hash(i,3)*16,rot=t*.15*(i%2?1:-1)+i;
    if(sharp){let p=[];for(let j=0;j<7;j++){let a=rot+j*PI*2/7,rr2=r*(j%2?.35+hash(i*7+j)*.3:1.1);p.push([cx+C(a)*rr2,cy+S(a)*rr2])}pl(p,'#9fa3b2',5)}else el(cx,cy,r,r*.82,'#e9c98b',5,rot)}
   g.restore();el(x,480,300,300,null,14);tag(lab,x,850,44,sharp?'#ffc94a':'#8fd8ff')}g.globalAlpha=1;return}
 room('#2c2f4a','#1a1c33','#4b4660');let u=t-L(sc,1),sn=(u%1.9)>1.35,s2=(u%1.9)>1.35&&(u%1.9)<1.6;
 for(let i=0;i<40;i++){g.globalAlpha=.5;el((hash(i)*1920+t*20*(hash(i,2)-.5)*4+1920)%1920,(hash(i,3)*800+t*12)%800+60,3,3,'#b8bccb',0)}g.globalAlpha=1;
 astro(900,880,1.6,t,{helmet:false,dust:.9,face:sn?'sneeze':'worried',r:s2?-.06:0,arms:sn?[.9,.9]:[.25,.25]});
 if(sn){let q=seg(u%1.9,1.35,1.75);at(1240,330,lerp(.6,1.1,out(q)),-.1,()=>{g.globalAlpha=1-q*.6;txt('ACHOO!',0,0,110,'#ffc94a','center',14);g.globalAlpha=1});puffs(1060,360,q*.8,8)}
 g.globalAlpha=seg(t,L(sc,1)+1,L(sc,1)+1.4);tag('"LUNAR HAY FEVER"',560,250,46);g.globalAlpha=1},
month1(t,d,sc){let a=L(sc,1),b=L(sc,2),su=seg(t,a,b-.2),night=t>b?0:0,hot=t>b&&t<b+(d-b)*.5,cold=t>=b+(d-b)*.5;
 let dark=t<a?0:t<b?seg(su,.82,1):(cold?1:0);
 g.fillStyle='#02030a';g.fillRect(0,0,1920,1080);space(t,'#02030a','#0a0e28',140);
 if(t>=a&&t<b){let sx=lerp(160,1760,su),sy=560-S(su*PI)*420;sun(sx,sy,60)}
 if(hot)sun(380,180,64);earth(1700,170,58,t);
 ground(720,0,dark?'#4e5262':'#c2c5cf',dark?'#3a3e4d':'#979bab');g.globalAlpha=dark*.35;g.fillStyle='#0a1240';g.fillRect(0,0,1920,1080);g.globalAlpha=1;
 let sh=cold?S(t*50)*5:0;astro(760+sh,720,1.05,t,{face:hot?'tired':cold?'worried':'smile',arms:cold?[.6,.6]:[.25,.25],look:[1,-1]});
 if(hot)for(let i=0;i<3;i++){let q=(t*.8+i/3)%1;el(830+i*12,330+q*90,6,9,'#8fe1ff',3)}
 if(t<a){let v=seg(t,.3,.7);g.globalAlpha=v;at(1380,400,1,0,()=>{el(0,0,150,150,'#151b48',8);el(0,0,150,150,null,8);let an=-PI/2+ez(seg(t,.6,a))*PI*2;g.beginPath();g.moveTo(0,0);g.arc(0,0,140,-PI/2,an);g.closePath();ps('rgba(255,201,74,.45)',0);el(C(an)*140,S(an)*140,24,24,'#fff3c2',5)});tag('1 MOON DAY ≈ 29.5 EARTH DAYS',1380,620,40);g.globalAlpha=1}
 if(t>=a&&t<b){tag(su<.85?'≈ 14 DAYS OF SUNLIGHT':'≈ 14 DAYS OF DARKNESS',960,220,46,su<.85?'#ffc94a':'#8fd8ff')}
 if(t>=b){let v=hot?seg(t,b,b+1.2):1-seg(t,b+(d-b)*.5,b+(d-b)*.5+1.2)*2;thermo(1450,560,hot?lerp(0,1,v):-seg(t,b+(d-b)*.5,b+(d-b)*.5+1.2));tag(hot?'OVER +100 °C':'BELOW -130 °C',1450,240,52,hot?'#ff7a5c':'#8fd8ff')}},
base(t,d,sc){space(t,'#03050f','#11163a',90);sun(240,140,50);
 g.fillStyle='#7e7b7a';g.fillRect(0,420,1920,660);for(let i=0;i<5;i++){g.fillStyle=['#86827f','#77736f','#6d6965','#64605d','#5a5653'][i];g.fillRect(0,520+i*120,1920,120)}
 g.beginPath();g.moveTo(300,420);g.bezierCurveTo(500,180,1420,180,1620,420);g.closePath();ps('#9a968f',7);ground(420,0,'rgba(0,0,0,0)','#8d8983');
 for(let i=0;i<6;i++){let q=((t*.7+i/6)%1);ln([[240+60*i,140+50*i],[lerp(240+60*i,500+150*i,q),lerp(140+50*i,300+20*i,q)]],'rgba(255,220,120,.55)',4)}
 rr(420,470,1080,360,120,'#f3e3c0',8);for(let i=0;i<3;i++)el(600+i*360,520,40,14,'#fff6c8',0);
 el(560,760,60,22,'#5d4a3a',5);rr(530,690,60,70,14,'#c4703a',5);el(560,680,50,40,'#57b56e',5);
 rr(1220,700,220,80,16,'#7d8ad6',6);rr(1220,660,70,44,12,'#fff',5);
 rr(760,740,280,24,8,'#a46a3c',5);ln([[800,764],[800,826]],INK,10);ln([[1000,764],[1000,826]],INK,10);
 astro(900,826,1.05,t,{helmet:false,face:'smile',arms:[.4,1.3],legs:[.2,-.2],hold:(x,y)=>rr(x-14,y-40,30,40,8,'#ff8a3d',5)});
 g.globalAlpha=seg(t,.5,.9);tag('THICK MOON SOIL',960,300,42);arrow(960,330,960,420,'#ffc94a',8);tag('WARM & SAFE',1180,560,38,'#8fd8ff');g.globalAlpha=1},
month6(t,d,sc){space(t,'#02030c','#0b1030',220);let sh=C(t*.55);earth(1270,370,230,t,sh);ground(830,0);
 el(520,820,140,60,'#8a8e9c',7);astro(500,770,1,t,{legs:[1.45,1.25],arms:[.5,.25],face:'smile',look:[1,-1]});
 if(t>L(sc,1)){g.globalAlpha=seg(t,L(sc,1),L(sc,1)+.4);tag('IT NEVER RISES OR SETS',1270,700,44);g.globalAlpha=1}},
year1(t,d,sc){room('#222a58','#121738','#2d3160');let r=walk(t,9,.55);treadmill(620,880,1.25,t);
 ln([[600,560],[600,120]],'#ffc94a',6);ln([[640,560],[700,120]],'#ffc94a',6);
 astro(620,850+Math.abs(S(t*9))*-10,1.25,t,{helmet:false,legs:r.legs,arms:[.5+S(t*9)*.5,.5-S(t*9)*.5],face:t>L(sc,3)?'tired':'smile'});
 let p=ez(seg(t,L(sc,1),d)),v=seg(t,L(sc,0)+.3,L(sc,0)+.8);g.globalAlpha=v;
 meter(1080,330,460,'MUSCLE',lerp(1,.8,p),'#ff7a8a');meter(1080,520,460,'BONE',lerp(1,.86,p),'#f4efe2',t>L(sc,2)?'-1%/MONTH':null);
 if(t>L(sc,2))txt('(SPACE STATION, HIPS)',1080,600,30,'#9aa3d8','left',6);
 if(t>L(sc,3)){g.globalAlpha=seg(t,L(sc,3),L(sc,3)+.4);tag('≈ 2 HOURS OF EXERCISE / DAY',1340,760,40)}g.globalAlpha=1},
taller(t,d,sc){room('#28305f','#151a3d','#383466');let gr=ez(seg(t,.8,L(sc,1)));
 ln([[820,880],[820,250]],'#ffc94a',8);for(let i=0;i<14;i++)ln([[820,880-i*45],[i%2?850:870,880-i*45]],'#ffc94a',5);
 astro(640,880,1.35,t,{helmet:false,tall:.06*gr,face:gr>.5?'o':'smile'});let hy=880-(338+82)*1.35*(1+.06*gr);ln([[560,hy],[900,hy]],'#8fd8ff',6);
 if(gr>.3){g.globalAlpha=seg(gr,.3,.6);tag('+1 TO 2 cm',1000,hy,40,'#8fd8ff');g.globalAlpha=1}
 spine(1460,860,1.05,lerp(6,26,gr));tag('SPINE DISCS',1460,200,40);
 if(t>L(sc,1)){g.globalAlpha=seg(t,L(sc,1),L(sc,1)+.4);tag('IN SPACE: UP TO +3%',1170,440,38,'#ffc94a');tag('ON THE MOON: LESS',1170,540,38,'#8fd8ff');g.globalAlpha=1}},
year5(t,d,sc){space(t,'#02030c','#0d1234',150);let fl=1+.25*S(t*6);sun(200,170,60*fl);ground(780,0);
 for(let i=0;i<34;i++){let q=((t*.9+hash(i))%1),x0=200+hash(i,2)*600,y0=170+hash(i,3)*200,x=lerp(x0,x0+2000,q),y=lerp(y0,y0+1100*(.4+hash(i,4)*.5),q);ln([[x,y],[x-60,y-30]],'rgba(170,255,120,.8)',4)}
 let a=L(sc,1),b=L(sc,2),run=seg(t,b+.4,d-.6),x=lerp(860,1510,ez(run));
 dome(1560,782,1,1);if(run<.98)astro(x,780-(run>0?Math.abs(S(t*10))*16:0),1,t,{...(run>0&&run<1?walk(t,10,.5):{}),face:t>b?'worried':'smile',look:[1,-.2]});
 if(t<a){g.globalAlpha=seg(t,.6,1);tag('NO THICK AIR',540,420,40,'#8fd8ff');tag('NO MAGNETIC FIELD',540,520,40,'#8fd8ff');g.globalAlpha=1}
 if(t>=a){let v=seg(t,a,a+.4),n=Math.round(lerp(1,200,ez(seg(t,a+.6,a+2.4))));g.globalAlpha=v;rr(1130,170,560,260,34,'rgba(10,14,44,.88)',6);txt('RADIATION vs EARTH',1410,225,34,'#c9d2ff','center',0);txt('≈ ×'+n,1410,330,120,'#a8ff7a','center',10);g.globalAlpha=1}
 if(t>b){g.globalAlpha=.18+.14*S(t*12);g.fillStyle='#ff2a3a';g.fillRect(0,0,1920,1080);g.globalAlpha=1;tag('SOLAR STORM! TAKE SHELTER',720,230,44,'#ff5a5a','#fff')}},
mind(t,d,sc){if(t<L(sc,1)){space(t);earth(330,540,190,t);moonDisk(1620,540,70);
  g.setLineDash([16,16]);ln([[540,540],[1540,540]],'rgba(255,255,255,.5)',5);g.setLineDash([]);tag('≈ 384,400 km',1040,450,48);
  let q=(t%2.6)/2.6,px=q<.5?lerp(540,1540,q*2):lerp(1540,540,(q-.5)*2);for(let i=0;i<3;i++){g.beginPath();g.arc(px,540,18+i*16,-.9,.9);if(q>=.5){g.beginPath();g.arc(px,540,18+i*16,PI-.9,PI+.9)}ps(null,6,'#ffc94a')}
  g.globalAlpha=seg(t,1.5,2);tag('REPLY DELAY ≈ 2.6 SECONDS',1040,650,40,'#8fd8ff');g.globalAlpha=1;return}
 room('#252b55','#141838','#34305c');rr(1150,200,560,420,30,'#0a0e2a',10);g.save();g.beginPath();g.roundRect(1150,200,560,420,30);g.clip();space(t,'#02030c','#0b1030',40);g.fillStyle='#9a9eab';g.fillRect(1150,500,560,140);earth(1580,300,46,t);g.restore();
 rr(780,760,260,120,20,'#5d6378',6);astro(900,780,1.2,t,{helmet:false,legs:[1.3,1.1],face:'sad',look:[1,-.3]});
 const B=[[620,270,(x,y)=>{el(x,y-30,90,50,'#c8d0e0',5);for(let i=0;i<6;i++){let q=(t*1.2+i/6)%1;ln([[x-70+i*28,y+10+q*60],[x-76+i*28,y+30+q*60]],'#58b6ff',5)}}],
  [300,520,(x,y)=>{for(let i=0;i<4;i++){g.beginPath();g.moveTo(x-90+((t*120+i*40)%60),y-50+i*30);g.quadraticCurveTo(x,y-80+i*30,x+90,y-50+i*30);ps(null,7,'#8fd8ff')}}],
  [640,560,(x,y)=>{g.fillStyle='#57b56e';g.fillRect(x-130,y+10,260,80);for(let i=0;i<14;i++)ln([[x-120+i*18,y+14],[x-116+i*18+S(t*3+i)*8,y-40]],'#3f9a56',6)}]];
 B.forEach(([x,y,fn],i)=>{let v=seg(t,L(sc,1)+i*.9,L(sc,1)+i*.9+.35);if(v>0)at(x,y,bk(v),0,()=>bubble(0,0,130,()=>fn(0,0)))})},
year10(t,d,sc){let a=L(sc,1),b=L(sc,2),c3=L(sc,3);
 if(t<a){let h=a*.5;if(t<h){space(t,'#02030a','#10153a');earth(1650,180,60,t);ground(780);let u=seg(t,.3,h);capsule(960,760-ez(u)*900,1.3,0,1,t);puffs(960,780,u*1.2,10)}
  else{let q=g.createLinearGradient(0,0,0,1080);q.addColorStop(0,'#5fb2ff');q.addColorStop(1,'#cdeaff');g.fillStyle=q;g.fillRect(0,0,1920,1080);for(let i=0;i<5;i++)el((hash(i)*2200+t*30)%2200-140,150+hash(i,2)*300,130,40,'#fff',0);
   g.fillStyle='#5fbf63';g.fillRect(0,860,1920,220);ln([[0,860],[1920,860]],INK,7);let u=seg(t,h,a);chute(960,lerp(-50,780,u),1);capsule(960,lerp(-50,780,u),1.1)}return}
 let q=g.createLinearGradient(0,0,0,1080);q.addColorStop(0,'#69b8ff');q.addColorStop(1,'#d6eeff');g.fillStyle=q;g.fillRect(0,0,1920,1080);g.fillStyle='#5fbf63';g.fillRect(0,860,1920,220);ln([[0,860],[1920,860]],INK,7);
 if(t<c3){let wob=S(t*2.6)*.07;capsule(1560,860-40,1.1);
  let bar=t>b?bk(seg(t,b,b+.5)):0;if(bar>0)at(860,592,1,wob,()=>at(0,0,bar,0,()=>{ln([[-300,0],[300,0]],INK,22);ln([[-300,0],[300,0]],'#9aa1b5',10);for(let k of[-1,1]){rr(k*250-28,-90,56,180,12,'#2b2f45',6);rr(k*200-24,-70,48,140,12,'#3c4160',6)}}));
  astro(860,866,1.3,t,{helmet:false,squash:.9,r:wob,face:'tired',arms:t>b?[2.3,2.3]:[.15,.15],legs:[-.18,.18]});
  for(let i=0;i<4;i++){let yy=((t*.8+i/4)%1);arrow(1240+i*150,420+yy*120,1240+i*150,520+yy*120,'#ff7a5c',10)}
  if(t>b){g.globalAlpha=seg(t,b,b+.4);tag('FEELS LIKE HEAVY WEIGHTS',1440,320,44);g.globalAlpha=1}
  else{g.globalAlpha=seg(t,a+.4,a+.8);tag('EARTH: 6× THE MOON\'S GRAVITY',1440,320,42);g.globalAlpha=1}return}
 for(let k of[0,1]){ln([[520,700+k*0],[1500,700]],INK,18);ln([[520,700],[1500,700]],'#c9cfdb',8)}for(let x of[540,1480])ln([[x,700],[x,860]],INK,14);
 let u=seg(t,c3,d),x=lerp(620,1300,u);astro(x,866,1.15,t,{helmet:false,...walk(t,3,.25),arms:[1.1,1.1],face:'worried'});
 astro(x+230,866,1.15,t,{helmet:false,suit:'#ffffff',face:'smile',arms:[.9,.3],flip:true,noPack:true});
 g.globalAlpha=seg(t,c3,c3+.4);meter(160,260,460,'RECOVERY',lerp(.1,.65,u),'#7df0a0');tag('MONTHS OF TRAINING',1340,260,42);g.globalAlpha=1},
outro(t,d,sc){let q=g.createLinearGradient(0,0,0,1080);q.addColorStop(0,'#050a26');q.addColorStop(1,'#25306a');g.fillStyle=q;g.fillRect(0,0,1920,1080);space(t,'rgba(0,0,0,0)','rgba(0,0,0,0)',120);
 moonDisk(1480,300,120);g.beginPath();g.moveTo(0,860);g.quadraticCurveTo(900,760,1920,880);g.lineTo(1920,1080);g.lineTo(0,1080);g.closePath();ps('#1f4a3a',7);
 astro(560,842,1.2,t,{helmet:false,suit:'#4a7bd0',noPack:true,face:'smile',look:[1,-1]});
 if(t<L(sc,1)){let p=seg(t,.5,L(sc,1));g.globalAlpha=seg(t,.3,.7);meter(140,300,460,'MUSCLE',lerp(.8,1,ez(p)),'#ff7a8a','BACK');meter(140,470,460,'BONE',lerp(.86,.92,ez(p)),'#f4efe2','PARTLY');g.globalAlpha=1}
 else{let v=bk(seg(t,L(sc,1),L(sc,1)+.5));at(1000,250,v,0,()=>{txt('WOULD YOU GO?',0,0,120,'#ffc94a','center',16)});if(t>L(sc,1)+.8){let w=bk(seg(t,L(sc,1)+.8,L(sc,1)+1.2));at(1000,390,w,0,()=>{tag('YES',-150,0,60,'#7df0a0');tag('NO',150,0,60,'#ff7a8a')})}}}
};
