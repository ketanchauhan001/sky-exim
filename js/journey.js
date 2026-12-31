(()=>{
const T=document.querySelector(".fx");if(!T)return;
const $=q=>T.querySelector(q),scene=$(".scene"),v=$("video"),strip=$(".strip"),big=$(".giant"),spd=$(".spd"),cards=[...T.querySelectorAll(".svc")];
const CDN="https://d2ol7oe51mr4n9.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/";
v.poster=CDN+"2307e4bf-be39-42b4-b579-e168aeccabf0.jpg";
v.src=CDN+(innerWidth<=900?"b3718419-7a0a-478d-bfb0-0ff8bef7f3f7.mp4":"409763c0-95f4-49d3-a601-dc564d55072b.mp4");
const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(b,n)),A=2.4;
let vw,vh,B,sw,bw,off,cur=0,want=0,last=scrollY,then=performance.now(),speed=0;
function size(){
  const tb=document.querySelector(".topbar");
  const hd=document.querySelector("header");
  off=(tb?tb.offsetHeight:0)+(hd?hd.offsetHeight:0);
  scene.style.top=off+"px";scene.style.height=innerHeight-off+"px";
  vw=scene.clientWidth;vh=scene.clientHeight;
  const narrow=vw<768||vw<=vh;T.classList.toggle("phone",narrow);
  T.style.setProperty("--u",(narrow?Math.min(vw/430,1.4):Math.min(vw/1440,vh/960))+"px");
  let w,h,x,y;
  if(narrow){w=1.55*vw;h=w*9/16;x=vw/2-.4*w;y=.36*vh-.448*h}else{const k=Math.max(vw/1920,vh/1080);w=1920*k;h=1080*k;x=(vw-w)/2;y=(vh-h)/2}
  Object.assign(v.style,{width:w+"px",height:h+"px",left:x+"px",top:y+"px"});
  scene.style.setProperty("--edge",y+.448*h+"px");scene.style.setProperty("--line",y+.9*h+"px");
  sw=strip.scrollWidth;bw=big.scrollWidth;B=(sw+.45*vw)/vw*1.1;
  T.style.height=(1+A+B)*vh+"px";
}
function frame(now){
  requestAnimationFrame(frame);
  const dt=Math.max(now-then,1),dy=Math.abs(scrollY-last);then=now;last=scrollY;
  speed+=(Math.min(99,dy/dt*1000/32)-speed)*.1;
  const r0=T.getBoundingClientRect();if(r0.bottom<0||r0.top>innerHeight)return;
  const y=off-r0.top,q=clamp(y/(A*vh)),r=clamp((y-A*vh)/(B*vh));
  if(v.duration){want=q*(v.duration-1/48);cur+=(want-cur)*.2;if(!v.seeking&&Math.abs(v.currentTime-cur)>1/60)v.currentTime=cur}
  scene.classList.toggle("settled",q>=.94);
  spd.textContent=String(Math.round(speed)).padStart(2,"0")+" KM/H";
  strip.style.transform=`translateX(${vw-r*(sw+.45*vw)}px)`;
  big.style.transform=`translate(${vw-r*(bw+vw)}px,-100%)`;
  cards.forEach(c=>c.style.setProperty("--s",clamp((.98-c.getBoundingClientRect().left/vw)/.3,-.4,1.6)*100+"%"));
}
v.addEventListener("seeked",()=>{if(Math.abs(v.currentTime-cur)>1/60)v.currentTime=cur});
v.addEventListener("loadedmetadata",size);addEventListener("resize",size);addEventListener("load",size);
document.fonts.ready.then(size);size();requestAnimationFrame(frame);
})();
