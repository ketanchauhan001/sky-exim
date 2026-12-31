const head=document.querySelector("header");
addEventListener("scroll",()=>head.classList.toggle("small",head.classList.contains("small")?scrollY>20:scrollY>120),{passive:true});
if(!matchMedia("(prefers-reduced-motion: reduce)").matches&&"IntersectionObserver" in window){
  const io=new IntersectionObserver(list=>list.filter(x=>x.isIntersecting).forEach((x,i)=>{
    const el=x.target;io.unobserve(el);
    el.style.animationDelay=i%6*0.1+"s";el.classList.replace("pre","in");
    el.addEventListener("animationend",()=>{el.classList.remove("in");el.style.animationDelay=""},{once:true});
    const b=el.querySelector("b");
    if(b&&/^[0-9]+$/.test(b.textContent)){
      const n=+b.textContent,t0=performance.now();
      const step=t=>{const p=Math.max(0,Math.min(1,(t-t0)/1200));b.textContent=Math.round(n*p);if(p<1)requestAnimationFrame(step)};
      requestAnimationFrame(step);
    }
  }),{threshold:0.1});
  document.querySelectorAll("main h2,.grid>*,.stats p,.founder,.steps li,.mv article,.story>div,.cta,.map,form,footer>div").forEach(el=>{el.classList.add("pre");io.observe(el)});
}
const lb=document.getElementById("lb");
if(lb){
  const li=lb.querySelector("img");
  document.querySelectorAll(".cert-card").forEach(c=>c.onclick=()=>{li.src=c.querySelector("img").src;lb.hidden=false});
  lb.onclick=ev=>{if(ev.target!==li)lb.hidden=true};
  addEventListener("keydown",ev=>{if(ev.key==="Escape")lb.hidden=true});
}
