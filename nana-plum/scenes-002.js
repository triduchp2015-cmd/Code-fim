// Tập 2: tiểu hành tinh. Dùng lại các hàm vẽ chung trong render.html.
function night(t,v=0,red=0){let q=g.createLinearGradient(0,0,0,1300);q.addColorStop(0,'#0f1440');q.addColorStop(1,red?'#b2456a':'#4a4fa8');g.fillStyle=q;g.fillRect(-200,-200,1480,2400);
 for(let i=0;i<70;i++){let x=(i*397.3)%1200-60,y=((i*613.7+v*t*(i%3+1)*.5)%2100)-100,r=2.5+(i%4)*1.4;g.globalAlpha=.55+.45*S(t*3+i);g.fillStyle='#fff3c9';if(v){g.fillRect(x-r/2,y,r,r+v*.07)}else{g.beginPath();g.arc(x,y,r,0,7);g.fill()}}g.globalAlpha=1}
function observ(x,y,s,r){at(x,y,s,r,()=>{rr(-125,-130,250,330,8,'#e9e4f2');g.beginPath();g.arc(0,-130,140,PI,0);g.closePath();ps('#8b93c9');at(10,-210,1,-.5,()=>rr(-30,-150,60,190,10,'#5b6299'));rr(-34,40,68,130,30,'#5b6299')})}
function hill(t,no){if(!no)observ(905,1010,1,0);
 g.beginPath();g.moveTo(-200,1180);g.quadraticCurveTo(300,1060,1280,1170);g.lineTo(1280,2300);g.lineTo(-200,2300);g.closePath();ps('#3f9a5c',9);
 for(let i=0;i<26;i++){let h=k=>{let v=S(i*k)*9999;return v-Math.floor(v)},x=40+h(12.9)*1000,y=1250+h(78.2)*620;ln([[x-14,y-20],[x,y],[x+6,y-28],[x+10,y],[x+26,y-18]],'#2c7a48',6)}}
function asteroid(x,y,s,t,o={}){let col=o.col||'#b98563',dk=o.dk||'#8a5c43';
 if(o.fire!=null)at(x,y,s,o.fire,()=>{[['#ff6b3d',1],['#ffb13d',.72],['#fff0a8',.42]].forEach(([c2,k],j)=>{let p=[[-310*k,0]];for(let i=0;i<=8;i++)p.push([(-310+i*77.5)*k,(i%2?-470:-760-70*S(t*17+i*2+j))*k]);p.push([310*k,0]);pl(p,c2,j?0:10)})});
 at(x+(o.shiver?S(t*55)*5:0),y,s,o.r||0,()=>{g.scale(o.sx||1,o.sy||1);let body=()=>{g.beginPath();for(let i=0;i<=40;i++){let a=i*PI/20,r=o.round?320:320+18*S(a*3+1)+14*S(a*5);i?g.lineTo(C(a)*r,S(a)*r):g.moveTo(C(a)*r,S(a)*r)}g.closePath()};
 body();ps(col,0);g.save();body();g.clip();g.fillStyle='rgba(255,255,255,.16)';g.beginPath();g.ellipse(-120,-190,160,80,-.6,0,7);g.fill();
 [[-230,60,46],[240,-30,38],[190,200,50],[-120,235,34],[60,-250,40]].forEach(q=>el(q[0],q[1],q[2],q[2]*.8,dk,6));
 if(o.hole){el(205,175,105,85,'#8e90ad',9);el(205,175,84,66,'#3a3a5a',0);
  if(o.patch>0){g.save();g.beginPath();g.rect(90,70,240*o.patch,220);g.clip();g.beginPath();g.ellipse(205,175,118,96,0,0,7);g.clip();for(let i=0;i<8;i++){g.fillStyle=i%2?'#ffd166':'#8e4fd0';g.fillRect(80,70+i*28,260,28)}g.restore();
   if(o.patch>=.999){g.beginPath();g.ellipse(205,175,118,96,0,0,7);g.setLineDash([22,16]);ps(null,8,'#ff5d8f');g.setLineDash([])}}}
 if(o.wool){for(let i=0;i<5;i++){g.beginPath();g.moveTo(-360,130+i*46);g.quadraticCurveTo(0,190+i*46,360,130+i*46);ps(null,47,i%2?'#ffd166':'#8e4fd0')}for(let i=0;i<4;i++){g.beginPath();g.moveTo(-360,-345+i*46);g.quadraticCurveTo(0,-300+i*46,360,-345+i*46);ps(null,47,i%2?'#ffd166':'#8e4fd0')}}
 g.restore();body();ps(null,11);if(o.wool){el(0,-352,62,58,'#ff5d8f',9);for(let i=0;i<7;i++)ln([[-40+i*13,-372+(i%2)*26],[-32+i*13,-352+(i%2)*26]],'#b92f62',5)}
 for(let k of[-1,1]){el(k*110,-60,74,74,'#fffbe9',9);el(k*110+(o.lx||0)*24,-56+(o.ly||0)*24,32,37,INK,0);el(k*110+(o.lx||0)*24+11,-70+(o.ly||0)*24,11,11,'#fff',0);
  if(o.happy){g.beginPath();g.arc(k*110,-60,74,PI,0);g.closePath();ps(o.wool?'#d9a27c':col,9)}else{let a=o.sad?-34:40;pl([[k*34,-112+a],[k*190,-112-a],[k*190,-140-a],[k*34,-140+a]],dk,7)}}
 let m=o.mouth||0;if(m>.05){el(0,90,40+100*m,14+70*m,'#5a1438',9);for(let i=-2;i<3;i++)pl([[i*38-17,92-64*m-Math.abs(i)*-8*m],[i*38+17,92-64*m+Math.abs(i)*8*m],[i*38,92-16*m]],'#fff',4)}else{g.beginPath();o.happy?g.arc(0,40,58,.35,PI-.35):g.arc(0,130,52,PI+.4,-.4);ps(null,10)}})}
function earth(x,y,r,t,sq=0){at(x,y,1,0,()=>{el(0,0,r*1.06,r*1.06,'rgba(143,225,255,.28)',0);el(0,sq*30,r,r-sq*30,'#2f83d0',10);g.save();g.beginPath();g.arc(0,0,r-5,0,7);g.clip();g.rotate(t*.04);[[-.45,-.6,.34],[-.2,-.42,.28],[.5,-.62,.3],[.62,-.35,.26],[.1,.2,.4],[-.6,.2,.3],[.05,-.88,.2]].forEach(q=>el(q[0]*r,q[1]*r,q[2]*r,q[2]*r*.68,'#49b36b',7,q[0]));g.restore()})}
function rocket(x,y,s,t,r,fire){at(x,y,s,r,()=>{if(fire){pl([[-48,0],[-70,120],[-26,90],[0,250+50*S(t*40)],[26,90],[70,120],[48,0]],'#ff8a3d',8);pl([[-24,0],[0,140+30*S(t*47)],[24,0]],'#fff0a8',0)}
 pl([[-60,-120],[-125,10],[-60,-10]],'#e2445c');pl([[60,-120],[125,10],[60,-10]],'#e2445c');g.beginPath();g.moveTo(-66,0);g.quadraticCurveTo(-100,-260,0,-420);g.quadraticCurveTo(100,-260,66,0);g.closePath();ps('#f4f1fb');g.beginPath();g.moveTo(-58,-300);g.quadraticCurveTo(-36,-366,0,-420);g.quadraticCurveTo(36,-366,58,-300);g.closePath();ps('#e2445c');el(0,-200,36,36,'#8fe1ff',9)})}
function scientist(x,y,s,t,o={}){let m=o.mouth||0,a=o.arms||0;at(x,y+(a?Math.abs(S(t*10))*-20:0),s,0,()=>{for(let k of[-1,1]){rr(k*42-22,-90,44,90,10,'#46406e');el(k*48,2,38,18,'#2b2347')}
 g.beginPath();g.moveTo(-72,-380);g.lineTo(-118,-60);g.lineTo(118,-60);g.lineTo(72,-380);g.closePath();ps('#f7f6ff');pl([[-34,-380],[0,-250],[34,-380]],'#49b3a6',6);ln([[0,-250],[0,-64]],INK,6);rr(30,-200,50,56,6,'#e4e2f3',5);
 for(let k of[-1,1]){let q=a?[[k*78,-340],[k*165,-400],[k*(140+S(t*17+k)*30),-530]]:[[k*78,-340],[k*130,-240],[k*112,-140]];ln(q,INK,50);ln(q,'#f7f6ff',35);el(q[2][0],q[2][1],25,25,'#8a5a3c',7)}
 for(let k of[-1,1])for(let i=0;i<3;i++)el(k*(88+i*9),-540+i*38,34,32,'#e8e3ee',7);el(0,-490,90,118,'#8a5a3c');
 for(let k of[-1,1]){el(k*36,-505,38,38,'#d8fbff',9);el(k*36+(o.lx||0)*9,-502+(o.ly||0)*9,a?8:11,a?9:12,INK,0)}ln([[-88,-515],[-74,-510]],INK,9);ln([[88,-515],[74,-510]],INK,9);el(0,-462,15,12,'#6f452c',5);
 if(m>.08)el(0,-420,30,8+30*m,'#5a1438',7);else ln([[-22,-418],[22,-424]],INK,8)})}
function yarn(x0,y0,x1,y1,sag,t){for(let[w,c2]of[[15,INK],[8,'#ff5d8f']]){g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo((x0+x1)/2+S(t*6)*10,(y0+y1)/2+sag,x1,y1);ps(null,w,c2)}}
Object.assign(scenes,{
a_hook(t,d,m){night(t,0,1);let u=t/d;asteroid(560+30*S(t*9),lerp(300,470,u),lerp(.95,1.3,u),t,{fire:0,mouth:.65+.2*S(t*9),ly:1,lx:-.2});hill(t);nana(470,1330,.92,t,{ly:.9})},
a_panic(t,d,m,sc){let w=t>L(sc,1)-.2;night(t,0,1);asteroid(600,150,.42,t,{fire:0,ly:1});at(540,1200,w?1.1:1,0,()=>at(-540,-1200,1,0,()=>{hill(t);scientist(w?250:270+S(t*6)*70,1310,1.02,t,{mouth:m.scientist,arms:1,lx:w?1:0});nana(720,1320,1.08,t,{mouth:m.nana,ly:.8})}))},
a_meteor(t,d,m,sc){let mv=ez((t-.7)/1.1),hit=L(sc,1)+.25,u=cl((t-hit+.5)/.5),sh=t>hit?Math.exp(-(t-hit)*6)*36:0;at(S(t*80)*sh,C(t*70)*sh,1,0,()=>{night(t,0,1);hill(t);let x=lerp(740,310,mv);
 if(t>hit){el(760,1315,170,44,'#2b4a35',8);el(760,1306,130,28,'#1d2f26',0)}
 nana(x,1320,1.05,t,{mouth:m.nana,r:S(t*22)*.07*(mv>0&&mv<1),still:mv>0&&mv<1,ly:t>hit+.6?0:.8,lx:t>hit+.6?1:0});
 if(u>0)asteroid(lerp(1150,760,u),lerp(-200,1220,u),.36,t,u<1?{fire:.3,ly:1}:{fire:null,happy:t>L(sc,2)-.1,r:.12});
 if(t>hit){for(let i=0;i<3;i++){let v=(t*.8+i/3)%1;g.globalAlpha=(1-v)*.6;el(700+i*60,1080-v*220,24+v*30,22+v*26,'#d7d3e6',5);g.globalAlpha=1}burst(760,1260,(t-hit)/.4,280)}})},
a_rocket(t,d,m,sc){let go=.9,v=Math.max(0,t-go),y=1290-v*v*520,sh=t>go?Math.exp(-v*1.4)*14:0,w=t>L(sc,1)-.15&&t<L(sc,2)-.1;at(S(t*80)*sh,C(t*66)*sh,1,0,()=>{night(t,0,1);hill(t);
 if(v<3)rocket(905,y,.95,t,0,t>go-.3);if(v>0)for(let i=0;i<10;i++){let k=cl(v*1.3-i*.03);if(k<1)el(905+(i-4.5)*80*k,1310-20*(i%3),50*(1-k)+12,42*(1-k)+10,'#d7d3e6',5)}
 scientist(175,1310,.92,t,{mouth:m.scientist,arms:w,lx:t<L(sc,1)?1:0,ly:v>0&&!w?-1:0});let tense=ez((t-L(sc,2)-.6)/.7);
 yarn(600,1120,v<1.9?880:860,v<1.9?y-10:-60,lerp(260,0,cl(v/1.6)),t);nana(540,1320-tense*60,1.05,t,{mouth:m.nana,ly:v>1?-1:.8,lx:v>1?.5:0,r:tense*.06,still:v>1.2})})},
a_space(t,d,m,sc){night(t,900);let u=ez(t/d);earth(540,lerp(1750,2000,u),lerp(1150,760,u),t);let sw=S(t*1.9)*.13;rocket(560,470,.8,t,S(t*2.3)*.05,1);let x=540+S(t*1.9)*-60,y=1230+S(t*2.7)*16;yarn(560,480,x+60,y-200,0,t);nana(x,y,1.02,t,{mouth:m.nana,r:sw,ly:t>L(sc,1)-.3?1:-.2,lx:t>L(sc,1)-.3?.6:.2})},
a_meet(t,d,m,sc){let w=t>L(sc,1)-.2,ro=w?0:ez(t/.4),sh=ro*8;night(t,60);at(S(t*70)*sh,C(t*61)*sh,1,0,()=>{asteroid(660,560,1.15,t,{fire:w?null:.35,mouth:ro*(.8+.15*S(t*28)),lx:-.8,ly:.8,sad:w,shiver:w});
 if(w)for(let i=0;i<6;i++){let v=(t*.7+i/6)%1;g.globalAlpha=1-v;el(330+i*120,230-v*110,9,9,'#e9fbff',3);g.globalAlpha=1}nana(330,1280+S(t*2)*14,.98,t,{mouth:m.nana,lx:.8,ly:-1,r:-ro*.14,still:w})})},
a_bounce(t,d,m,sc){night(t);let hit=L(sc,1),a=t-hit,q=a>0?Math.exp(-a*5)*C(a*20):0,y,ex=700,R=520;
 if(a<0){let u=cl(1+a/1.5);y=lerp(-250,560,u*u)}else{let p=1.15,k=(a%p)/p,h=360*Math.exp(-a*.12);y=560-h*4*k*(1-k)}
 let near=cl((y-470)/90),c2=a>-.15?near:0;earth(540,1300,R,t,c2);let sci=1;
 asteroid(540,y+30*c2,.66,t,{wool:1,happy:1,r:S(t*2)*.12,sx:1+.22*c2,sy:1-.22*c2});if(a>0)burst(540,785,a/.35,230);
 at(225,0,1,0,()=>scientist(0,1350,.62,t,{mouth:m.scientist,arms:t>L(sc,2)-.2&&t<L(sc,3)-.1,lx:.6,ly:-.8}));nana(830,1350,.66,t,{mouth:m.nana,len:.9,lx:t>L(sc,3)-.2?-1:0,ly:t>L(sc,3)-.2?0:.8})},
a_loop(t,d,m,sc){let a=L(sc,0)+1.25,hit=t-a,z=t>L(sc,2)-.2,c0=t-L(sc,1),u=ez(c0/1.6),sh=hit>0?Math.exp(-hit*6)*16:0;at(S(t*80)*sh,0,1,0,()=>{night(t);
 asteroid(lerp(760,560,u),lerp(330,430,u),lerp(.42,1.2,u),t,{round:1,col:'#dfe0ee',dk:'#a9abc6',sad:!u,ly:u?1:-.2,lx:u?-.1:0,mouth:u*(.45+.1*S(t*10)),shiver:z});
 if(hit<0)asteroid(lerp(-60,590,cl(t/a)),lerp(1000,420,cl(t/a)),.3,t,{wool:1,happy:1,r:t*6});else if(hit<1.4)asteroid(590-hit*700,420-hit*260,.3,t,{wool:1,happy:1,r:-t*6});burst(620,400,hit/.4,190);hill(t);
 nana(470,1330,1.08,t,{mouth:m.nana,len:z?.12:.95,ly:c0>0&&!z?-1:.8,lx:c0>0&&!z?.3:0})})}
});
