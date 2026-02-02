function send(){
  fetch("http://localhost:8000/autocomplete", {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify({
      code: document.getElementById("editor").value,
      language: "python"
    })
  }).then(r=>r.json()).then(d=>{
    document.getElementById("editor").value += d.suggestion
  })
}