(function(){
  var key='guio-qualificador-avancat-v1';
  function load(){try{return JSON.parse(localStorage.getItem(key)||'{}')}catch(e){return {}}}
  function save(o){try{localStorage.setItem(key,JSON.stringify(o))}catch(e){}}
  var st=load();
  document.querySelectorAll('input[type=checkbox]').forEach(function(c){
    if(st[c.id])c.checked=true;
    c.addEventListener('change',function(){st[c.id]=c.checked;save(st)});
  });
  var only=document.getElementById('onlysay');
  if(st._only){document.body.classList.add('only-say');only.setAttribute('aria-pressed','true')}
  only.addEventListener('click',function(){
    var on=document.body.classList.toggle('only-say');
    only.setAttribute('aria-pressed',on?'true':'false');st._only=on;save(st);
  });
  var ne=document.getElementById('noextra');
  if(st._noextra){document.body.classList.add('no-extra');ne.setAttribute('aria-pressed','true')}
  ne.addEventListener('click',function(){
    var on=document.body.classList.toggle('no-extra');
    ne.setAttribute('aria-pressed',on?'true':'false');st._noextra=on;save(st);
  });
  var nb=document.getElementById('navbtn'),toc=document.getElementById('toc');
  nb.addEventListener('click',function(){
    var o=toc.classList.toggle('open');nb.setAttribute('aria-expanded',o?'true':'false');
  });
  toc.addEventListener('click',function(e){if(e.target.closest('a'))toc.classList.remove('open')});
  if('IntersectionObserver' in window){
    var links={};toc.querySelectorAll('a').forEach(function(a){links[a.getAttribute('href').slice(1)]=a});
    var cur=null;
    var io=new IntersectionObserver(function(es){
      es.forEach(function(e){
        if(e.isIntersecting&&links[e.target.id]){
          if(cur)cur.classList.remove('on');cur=links[e.target.id];cur.classList.add('on');
        }
      });
    },{rootMargin:'-10% 0px -70% 0px'});
    document.querySelectorAll('article.slide,section.card,h2.part').forEach(function(s){io.observe(s)});
  }
})();
