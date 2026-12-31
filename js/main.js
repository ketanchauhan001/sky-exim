// Get a free key at web3forms.com using info@skyexim.com and paste it here
const ACCESS_KEY = "f4d15b5b-1b36-4f2e-a4d7-8109080e524b";
const m=document.getElementById("menu");
m.onclick=()=>m.setAttribute("aria-expanded",document.querySelector("nav").classList.toggle("open"));
const f=document.getElementById("f");
if(f){
  f.product.value=new URLSearchParams(location.search).get("product")||"";
  f.onsubmit=async ev=>{
    ev.preventDefault();
    const st=document.getElementById("st"),data=new FormData(f);
    data.append("access_key",ACCESS_KEY);data.append("subject","New enquiry from Sky Exim website");
    st.textContent="Sending...";
    try{
      const r=await fetch("https://api.web3forms.com/submit",{method:"POST",body:data});
      if(!(await r.json()).success)throw 0;
      st.textContent="Enquiry sent. We will reply soon.";f.reset();
    }catch{st.textContent="Could not send. Please email info@skyexim.com or WhatsApp +91 97255 95025.";}
  };
}