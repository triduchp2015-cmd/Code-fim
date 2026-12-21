// Tập 3: mặt trăng. Dùng lại hàm vẽ của render.html và scenes-002.js.
const MOON={round:1,col:'#dfe0ee',dk:'#a9abc6',hole:1};
const fl=(t,i)=>S(t*1.7+i*1.3)*14;
function sunRays(x,y,s,t){at(x,y,s,t*.25,()=>{for(let i=0;i<12;i++){let a=i*PI/6,r1=340,r2=470+25*S(t*4+i);pl([[C(a-.13)*r1,S(a-.13)*r1],[C(a)*r2,S(a)*r2],[C(a+.13)*r1,S(a+.13)*r1]],i%2?'#ffb13d':'#ffd23f',8)}})}
function heart(x,y,s,r){at(x,y,s,r,()=>{g.beginPath();g.moveTo(0,30);g.bezierCurveTo(-70,-30,-30,-70,0,-30);g.bezierCurveTo(30,-70,70,-30,0,30);ps('#ff5d8f',7)})}
Object.assign(scenes,{
m_hook(t,d,m){night(t,0,1);let u=t/d;asteroid(880,200,.2,t,{wool:1,sad:1,lx:-1,ly:1});asteroid(540+20*S(t*7),lerp(330,470,u),lerp(.85,1.15,u),t,{...MOON,mouth:.55+.2*S(t*8),ly:1,lx:-.1});hill(t);nana(470,1330,.92,t,{ly:.9})},
m_panic(t,d,m,sc){let w=t>L(sc,1)-.2;night(t,0,1);asteroid(600,170,.45,t,{...MOON,ly:1,mouth:.3});at(540,1200,w?1.1:1,0,()=>at(-540,-1200,1,0,()=>{hill(t);scientist(w?250:270+S(t*6)*70,1310,1.02,t,{mouth:m.scientist,arms:1,lx:w?1:0});nana(720,1320,1.08,t,{mouth:m.nana,ly:.8})}))},
m_float(t,d,m,sc){let L1=L(sc,1),L2=L(sc,2),land=L2+.35,up=ez((t-.2)/2.5),sh=t>land?Math.exp(-(t-land)*6)*30:0;
 at(S(t*80)*sh,C(t*70)*sh,1,0,()=>{night(t,0,1);asteroid(560,40,.6,t,{...MOON,ly:1,mouth:.4});hill(t,1);
 for(let i=0;i<9;i++)el(60+i*120,1260+(i*53)%120-up*(150+(i*97)%400)+fl(t,i),16+(i%3)*8,13+(i%3)*6,'#8b93c9',5);
 let ox,oy,orr;if(t<L2-.2){let v=ez((t-.3)/1.6);ox=lerp(905,580,ez((t-.3)/(L2-.5)));oy=1010-380*v+fl(t,2)*v;orr=S(t*1.5)*.25*v}else{let v=cl((t-(L2-.2))/.55);ox=580;oy=lerp(630,1160,v*v);orr=0}
 let nx=580,ny=1320-620*ez((t-L1+.1)/(land-L1+.1))-60*ez((t-land)/2),sy=1310-560*ez((t-L1+.2)/1.6);
 observ(ox,oy,1,orr);if(t>land)burst(580,1290,(t-land)/.4,260);
 at(140,sy-200,1,Math.max(0,t-L1+.2)*1.1,()=>scientist(0,200,.66,t,{mouth:m.scientist,arms:1,lx:.5}));
 ball(nx+190,ny-150+fl(t,5),32,t*2);nana(nx,ny+(ny<1300?fl(t,1):0),1,t,{mouth:m.nana,ly:t>L(sc,3)-.2?1:.8,r:S(t*1.3)*.05})})},
m_up(t,d,m,sc){night(t,600);let u=ez(t/d);earth(540,lerp(1750,2150,u),lerp(1050,700,u),t);asteroid(540,lerp(-250,170,u),.85,t,{...MOON,ly:1,mouth:.3});
 let nx=540+S(t*1.6)*50,ny=1250+S(t*2.4)*16,look=t>L(sc,1)-.3;yarn(nx+60,ny-200,560,2100,0,t);nana(nx,ny,1,t,{mouth:m.nana,r:S(t*1.6)*.1,ly:look?1:-.6,lx:look?.4:0})},
m_meet(t,d,m,sc){let w=t>L(sc,1)-.3,ro=w?0:ez(t/.35)*(t<L(sc,1)-.7?1:ez((L(sc,1)-.3-t)/.4)),sh=ro*9;night(t,40);at(S(t*70)*sh,C(t*61)*sh,1,0,()=>{
 asteroid(150,330,.26,t,{wool:1,sad:1,lx:1,ly:.3});asteroid(600,600,1.15,t,{...MOON,mouth:ro*(.85+.1*S(t*30)),lx:-.7,ly:.8,sad:w});
 if(ro>.1)for(let i=0;i<9;i++){let v=(t*1.6+i/9)%1;g.globalAlpha=1-v;let a=.35+i*.3;ln([[600+C(a)*(300+v*300),720+S(a)*(180+v*260)],[600+C(a)*(370+v*300),720+S(a)*(230+v*260)]],'#fff',12);g.globalAlpha=1}
 nana(330,1290+S(t*2)*14,.98,t,{mouth:m.nana,lx:.8,ly:-1,r:-ro*.14,still:w})})},
m_darn(t,d,m,sc){let L1=L(sc,1),L2=L(sc,2),p=lerp((sc.opt&&sc.opt.p0)||0,1,ez((t-.3)/(L1-.2))),hap=t>L1-.1,u=ez((t-L2)/1.6);night(t,40);
 let ms=lerp(1.15,.62,u),mx=lerp(600,640,u),my=lerp(600,380,u);asteroid(mx,my,ms,t,{...MOON,patch:p,happy:hap,ly:.8,lx:-.4});
 if(!hap)for(let k=0;k<2;k++)ln([[350+k*30,1110],[mx+205*ms-30+S(t*14+k*3)*30,my+175*ms+C(t*14+k*3)*20]],'#ff5d8f',7);
 at(170,lerp(700,520,u),1,PI+S(t)*.2,()=>scientist(0,240,.5,t,{mouth:m.scientist,arms:t>L2-.2}));
 if(hap)for(let i=0;i<8;i++){let v=(t*.35+i*.137)%1;g.globalAlpha=1-v;heart(mx-300+i*90,my+200-v*500,.45,S(t*2+i)*.3);g.globalAlpha=1}
 nana(330,1290+S(t*2)*14,.98,t,{mouth:m.nana,lx:hap?.5:.8,ly:hap?-.6:-1})},
m_loop(t,d,m,sc){let L1=L(sc,1),z=t>L(sc,2)-.2,u=out(t/1.6),pl2=t>L1-.2;night(t);g.globalAlpha=.5*u;let q=g.createLinearGradient(0,0,0,1900);q.addColorStop(0,'rgba(255,150,60,0)');q.addColorStop(1,'#ff9a3d');g.fillStyle=q;g.fillRect(0,0,1080,1920);g.globalAlpha=1;
 asteroid(250,360,.46,t,{...MOON,patch:1,happy:1});
 let sx=lerp(1500,800,u),sy=700,ss=lerp(.6,.95,u);sunRays(sx,sy,ss,t);asteroid(sx,sy,ss,t,{round:1,col:'#ffd23f',dk:'#f2a33a',lx:pl2?-.2:-1,ly:pl2?.7:-.4,sad:pl2,shiver:z});
 nana(400,1300+S(t*2)*14,1.05,t,{mouth:m.nana,len:z?.12:.95,ly:t>L1&&!z?-1:.8,lx:t>L1&&!z?.5:0})}
});
