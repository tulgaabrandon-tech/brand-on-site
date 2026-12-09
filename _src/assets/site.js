(function(){
var d=document,h=d.querySelector('.header');
d.documentElement.classList.remove('no-js');
function onScroll(){if(h)h.classList.toggle('scrolled',window.scrollY>20)}
onScroll();window.addEventListener('scroll',onScroll,{passive:true});
var b=d.querySelector('.burger');
if(b)b.addEventListener('click',function(){var o=d.body.classList.toggle('nav-open');b.setAttribute('aria-expanded',o)});
if('IntersectionObserver'in window){
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
 d.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
}else d.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')});
d.querySelectorAll('.gallery').forEach(function(g){
 var t=g.querySelector('.g-track');
 g.querySelectorAll('[data-dir]').forEach(function(btn){btn.addEventListener('click',function(){t.scrollBy({left:(+btn.dataset.dir)*t.clientWidth*.7,behavior:'smooth'})})});
});
var f=d.querySelector('.filters');
if(f){f.addEventListener('click',function(e){var btn=e.target.closest('button');if(!btn)return;
 f.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===btn)});
 var tag=btn.dataset.tag;d.querySelectorAll('.grid .card').forEach(function(c){c.hidden=tag!=='all'&&c.dataset.tags.split('|').indexOf(tag)<0})});}
})();
