async function send(){
 const m=i.value;
 const r=await fetch("http://localhost:8000/chat?message="+encodeURIComponent(m),{method:"POST"});
 const d=await r.json();
 o.textContent+=d.reply+"\n";
}
