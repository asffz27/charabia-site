<script>(function(){var n=document.querySelector('.nav-bar'),b=n&&n.querySelector('.nav-toggle');if(!b)return;
function set(o){n.classList.toggle('nav-open',o);b.setAttribute('aria-expanded',o?'true':'false');b.querySelector('.lbl').textContent=o?'Fermer':'Menu';}
b.addEventListener('click',function(){set(!n.classList.contains('nav-open'));});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('nav-open')){set(false);b.focus();}});
n.querySelectorAll('.nav-panel a').forEach(function(a){a.addEventListener('click',function(){set(false);});});})();</script>