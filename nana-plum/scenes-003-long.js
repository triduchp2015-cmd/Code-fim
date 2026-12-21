// Tập 3 bản dài 3 phút: các cảnh thêm. Dùng lại hàm vẽ của render.html, scenes-002.js, scenes-003.js.
function cow(x,y,s,r){at(x,y,s,r,()=>{for(let k of[-110,-50,50,110])rr(k-18,40,36,110,10,'#fff',7);el(0,170,0,0,null,0);
 el(0,0,175,105,'#fff');g.save();g.beginPath();g.ellipse(0,0,175,105,0,0,7);g.clip();el(-50,-30,55,40,INK,0);el(80,35,45,38,INK,0);g.restore();el(30,100,40,22,'#ffb3c1',6);
 ln([[170,-10],[230,30],[222,70]],INK,8);pl([[-215,-125],[-230,-160],[-195,-130]],'#ffe7a8',6);pl([[-145,-125],[-130,-160],[-165,-130]],'#ffe7a8',6);
 el(-180,-70,78,68,'#fff');el(-260,-95,30,16,'#fff',6,-.4);el(-210,-25,58,38,'#ffb3c1');el(-228,-25,7,9,INK,0);el(-192,-25,7,9,INK,0);el(-170,-90,12,15,INK,0);el(-205,-92,12,15,INK,0)})}
function bus(x,y,s,r){at(x,y,s,r,()=>{for(let k of[-1,1])el(k*160,125,50,50,'#2b2347');rr(-270,-130,540,250,40,'#ffcf3f');for(let i=0;i<4;i++)rr(-220+i*115,-95,90,80,14,'#8fe1ff',6);rr(-270,20,540,30,0,'#e2445c',6);el(255,60,16,16,'#fff6c9',5)})}
function sat(x,y,s,r){at(x,y,s,r,()=>{ln([[-200,0],[200,0]],INK,12);for(let k of[-1,1]){rr(k>0?90:-290,-55,200,110,8,'#3a6ea5');for(let i=1;i<4;i++)ln([[(k>0?90:-290)+i*50,-55],[(k>0?90:-290)+i*50,55]],'#8fe1ff',4)}
 rr(-65,-65,130,130,12,'#ffd166');ln([[0,-65],[0,-120]],INK,8);el(0,-130,46,16,'#e8ecf5',7);el(0,0,20,20,'#e2445c',5)})}
function rock(x,y,s,r){at(x,y,s,r,()=>{pl([[-50,-30],[-10,-55],[45,-40],[58,10],[25,50],[-35,45],[-60,10]],'#a9abc6',8);el(-8,-5,14,11,'#7f8199',0);el(22,22,9,7,'#7f8199',0)})}
function chalk(txt,x,y,sz,col='#f4f1e8'){g.font=`${sz}px Cap`;g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.fillText(txt,x,y)}
function upside(x,y,s,t,o){at(x,y,1,PI+S(t)*.2,()=>scientist(0,600*s*.45,s,t,o))}
function sunset(u){g.globalAlpha=.5*u;let q=g.createLinearGradient(0,0,0,1900);q.addColorStop(0,'rgba(255,150,60,0)');q.addColorStop(1,'#ff9a3d');g.fillStyle=q;g.fillRect(0,0,1080,1920);g.globalAlpha=1}
Object.assign(scenes,{
l_recap(t,d,m,sc){let L1=L(sc,1),go=L1+.6,u=cl((t-go)/.7),hit=go+.7,sh=t>hit?Math.exp(-(t-hit)*5)*22:0;night(t);earth(540,1560,620,t);
 at(S(t*70)*sh,C(t*60)*sh,1,0,()=>asteroid(760,330,.55,t,{...MOON,hole:t>hit,ly:t>hit?0:.8,lx:t>hit?0:-.5,mouth:t>hit?.5+.2*S(t*9):0,sad:t<hit}));
 let k=(t%1.1)/1.1,x,y,r=t*4;if(t<go){x=400;y=800-330*4*k*(1-k)}else if(u<1){x=lerp(400,700,u);y=lerp(800,390,u)}else{let v=t-hit;x=700-v*700;y=390+v*500+v*v*200}
 asteroid(x,y,.3,t,{wool:1,happy:t<hit,sad:t>=hit,r});if(t>hit)burst(710,380,(t-hit)/.4,200);chalk('LAST TIME...',540,150,80,'#ffd166')},
l_calc(t,d,m,sc){let w=t>L(sc,2)-.2&&t<L(sc,3)-.1;night(t,0,1);asteroid(640,150,.4,t,{...MOON,ly:1,mouth:.3});hill(t,1);
 at(300,900,1,0,()=>{ln([[-160,120],[-200,420]],INK,22);ln([[160,120],[200,420]],INK,22);rr(-240,-220,480,350,16,'#2f5a45',11);let s=Math.max(0,180-Math.floor(t)),c=`${Math.floor(s/60)}:${String(s%60).padStart(2,'0')}`;
  chalk('E = MOON²',0,-140,58);chalk(c,0,-20,130,'#ffd166');for(let i=0;i<3;i++)ln([[-190,70+i*20],[-60+i*60,62+i*24]],'#cfd8cf',5);g.globalAlpha=1});
 scientist(620,1320,.85,t,{mouth:m.scientist,arms:w,lx:w?.6:-1});nana(880,1325,.9,t,{mouth:m.nana,ly:.8,lx:t<L(sc,1)?-.6:0})},
l_wave(t,d,m,sc){let L1=L(sc,1),L2=L(sc,2),g0=ez(t/(L1+.5)),u=ez((t-L2)/1.2);night(t,0,1);sea(1080-50*g0,t,'#2b6ca8');hill(t,1);
 let p2=[lerp(lerp(1150,950,g0),760,u),lerp(lerp(900,420,g0),-250,u)],p3=[lerp(lerp(1200,640,g0),-250,u),lerp(lerp(900,560,g0),330,u)];
 tent([[1300,1500],[1150,900],p2,p3],400,t*.6,{col:'#3c8cc4',flip:true});
 let sx=lerp(260,-300,ez((t-L1-.5)/1.4));if(sx>-250)scientist(sx,1320,.95,t,{mouth:m.scientist,arms:1,lx:1});
 if(t>L2+.6)for(let i=0;i<16;i++){let y=(t*700+i*137)%700+500;el(250+i*30,y,6,12,'#8fe1ff',3)}
 nana(470,1330,1,t,{mouth:m.nana,ly:t>L2?-1:.8,lx:t>L2?.4:0})},
l_cow(t,d,m,sc){let L1=L(sc,1),L2=L(sc,2),L3=L(sc,3),u=ez(t/d);night(t,250,1);at(0,1100*u,1,0,()=>hill(t,1));
 let cu=ez((t+.2)/(L3+.2));cow(lerp(-150,840,cu),lerp(1600,820,cu)+fl(t,1),.85,S(t*.8)*.35);
 let bu=cl((t-L1+.1)/(d-L1+.1));if(bu>0)bus(lerp(1000,150,bu),lerp(2100,-300,bu),.8,.6-bu*.9);
 upside(lerp(110,150,ez((t-L2+.6)/1)),lerp(1900,780,ez((t-L2+.8)/1.2)),.6,t,{mouth:m.scientist,arms:1});
 nana(560,1300+fl(t,2),1,t,{mouth:m.nana,r:S(t*1.3)*.06,lx:t>L3-.3?.9:0,ly:t>L3-.3?-.4:.8})},
l_sat(t,d,m,sc){let L1=L(sc,1),L2=L(sc,2),L3=L(sc,3),L4=L(sc,4),T=(L2-.15)/.475,v=t/T;night(t,40);earth(540,2050,950,t);
 let lean=-150*ez((t-L1+.3)/.4)*(1-ez((t-L2-.7)/.5));nana(560,1250+fl(t,1),1,t,{mouth:m.nana,lean,still:lean<-20,ly:lean<-20?1:.8,lx:t>L4-.2?-1:0});
 if(v<1.2)sat(lerp(1300,-300,v),lerp(500,800,v),.6,t*3);
 if(t>L3-.7)upside(lerp(-250,220,ez((t-L3+.7)/1)),880,.6,t,{mouth:m.scientist,arms:t<L4})},
l_rocks(t,d,m,sc){let L2=L(sc,2),thr=t<L2;night(t,40);asteroid(560,360,.85,t,{...MOON,mouth:thr?.6+.2*S(t*12):0,ly:1,lx:0,sad:!thr});
 upside(160,820,.5,t,{mouth:m.scientist,arms:t>L2-.2&&t<L(sc,3)});
 let rk=t>.4&&t<L2+.3?.3*S((t-.4)*PI/.7):S(t*2.4)*.04;nana(560,1260,1,t,{mouth:m.nana,r:rk,ly:-.4,still:1});
 for(let k=0;.4+k*.7<L2;k++){let a=t-(.4+k*.7);if(a<0||a>1.6)continue;let side=k%2?1:-1,tx=560+side*250,ty=1100;rock(lerp(560,tx,a/.9),lerp(440,ty,a/.9),1.4,a*6)}},
l_cry(t,d,m,sc){let L2=L(sc,2),L1=L(sc,1),mx=lerp(600,520,ez((t-L2+.3)/.8)),my=620,s=1.15;night(t,40);asteroid(mx,my,s,t,{...MOON,sad:1,ly:.6,lx:-.3,shiver:t>L2});
 for(let k of[-1,1])for(let i=0;i<3;i++){let v=(t*.8+i/3+(k>0?.15:0))%1;el(mx+k*(110+20*v)*s,my+(10+v*260)*s,12,18,'#8fe1ff',4)}
 if(t>L2)for(let i=0;i<7;i++){let v=(t*1.5+i/7)%1,hx=mx+205*s,hy=my+175*s+(i-3)*22;g.globalAlpha=Math.sin(v*PI);ln([[hx-260+v*520,hy],[hx-140+v*520,hy+S(t*9+i)*12]],'#fff',7);g.globalAlpha=1}
 nana(300,1290+S(t*2)*14,.98,t,{mouth:m.nana,lx:.8,ly:-1})},
l_yarn(t,d,m,sc){let L1=L(sc,1),L2=L(sc,2),off=t>L2+.5,au=ez((t-L1+.2)/1.4),br=lerp(22,80,ez((t-L2-.2)/2.3));night(t,40);asteroid(800,430,.75,t,{...MOON,sad:1,ly:.8,lx:-.6});
 if(au>0){let ax=lerp(1300,820,au),ay=lerp(1250,1020,au);if(t>L2+.2&&t<d-.3){yarn(ax-60,ay,560,1330-br,90,t)}asteroid(ax,ay,.4,t,{wool:!off,sad:1,ly:.6,lx:-1,shiver:off})}
 ball(560,1340-br,br,t*2);nana(330,1290+S(t*2)*14,.98,t,{mouth:m.nana,lx:au>.5?.9:.4,ly:au>.5?.2:-.8})},
l_montage(t,d,m,sc){let p=.5*ez(t/(d-.4));night(t,40);asteroid(600,600,1.15,t,{...MOON,patch:p,sad:1,ly:.8,lx:-.4});
 for(let k=0;k<2;k++)ln([[350+k*30,1110],[600+205*1.15-30+S(t*14+k*3)*30,600+175*1.15+C(t*14+k*3)*20]],'#ff5d8f',7);
 asteroid(160,540,.3,t,{sad:1,shiver:1,ly:.8,lx:1});yarn(200,600,360,1100,120,t);
 upside(930,1050,.45,t,{});for(let i=0;i<3;i++){let v=(t*.6+i/3)%1;g.globalAlpha=1-v;chalk('Z',960+v*80,1180+v*-160+(i*0),40+v*40,'#e9fbff');g.globalAlpha=1}
 nana(330,1290+S(t*2)*14,.98,t,{mouth:m.nana,lx:.8,ly:-1})},
l_home(t,d,m,sc){let L1=L(sc,1),f0=L1+.8,land=f0+.5,ny=lerp(450,1330,ez(t/(L1+.2))),sh=t>land?Math.exp(-(t-land)*6)*26:0;
 at(S(t*80)*sh,C(t*70)*sh,1,0,()=>{night(t);asteroid(540,130,.42,t,{...MOON,patch:1,happy:1});g.globalAlpha=.25;pl([[480,250],[600,250],[820,1340],[260,1340]],'#fff3c0',0);g.globalAlpha=1;hill(t);
 let sy=t<f0?-500:lerp(-500,1320,cl((t-f0)/.5)**2);if(t>f0)scientist(210,sy,.85,t,{mouth:m.scientist,arms:t>L(sc,2)-.2&&t<L(sc,3),lx:.8});if(t>land)burst(210,1300,(t-land)/.4,220);
 nana(560,ny,1,t,{mouth:m.nana,ly:.8,lx:t>L(sc,3)-.2?-.6:0})})},
l_end(t,d,m,sc){let L1=L(sc,1),z=t>L(sc,2)-.2,u=out(t/2),pl2=t>L1-.2;night(t);sunset(u);asteroid(250,300,.42,t,{...MOON,patch:1,happy:1});
 let sx=lerp(1000,790,u),sy=lerp(1450,720,u),ss=.85;sunRays(sx,sy,ss,t);asteroid(sx,sy,ss,t,{round:1,col:'#ffd23f',dk:'#f2a33a',lx:pl2?-.3:-1,ly:pl2?.8:-.5,sad:pl2,shiver:z});hill(t);
 scientist(200,1325,.8,t,{lx:1,ly:-1,arms:pl2});nana(470,1335,1,t,{mouth:m.nana,len:z?.12:.95,ly:t>L1&&!z?-1:.8,lx:t>L1&&!z?.6:0})}
});
