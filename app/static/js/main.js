// cambiar tema entre collage y maximalism
function cambiarTema(modo){
    document.documentElement.setAttribute('data-theme', modo);
    localStorage.setItem('tema_seguridadvial', modo);
}

window.addEventListener('load', ()=>{
    const tema = localStorage.getItem('tema_seguridadvial') || 'collage';
    cambiarTema(tema);
});