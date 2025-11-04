async function preguntarAI(){
    const q = document.getElementById('pregunta').value;
    const res = await fetch('/ai', {method:'POST', headers:{'Content-Type':'application/x-www-form-urlencoded'}, body:'q='+encodeURIComponent(q)});
    const json = await res.json();
    document.getElementById('respuesta').innerText = json.answer;
}