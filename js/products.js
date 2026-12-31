const q=document.querySelector(".search"),rc=document.querySelector(".res-count");
if(q)q.oninput=()=>{
  const v=q.value.trim().toLowerCase();let found=0;
  document.querySelectorAll("[data-k]").forEach(c=>{c.hidden=!c.dataset.k.includes(v);if(!c.hidden)found++});
  document.querySelector(".none").hidden=found>0;
  if(rc)rc.textContent=v?`Showing ${found} of ${rc.dataset.total} ${rc.dataset.label}`:`Showing ${rc.dataset.total} ${rc.dataset.label}`;
};
