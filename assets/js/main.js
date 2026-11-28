(function(){
  'use strict';
  var D=document,H=D.documentElement,LS='fpm-lang';
  var L=(H.getAttribute('lang')||'es').slice(0,2);
  var TX={
    es:{prev:'Imagen anterior',next:'Imagen siguiente',close:'Cerrar',img:'Imagen ampliada',shown:'Mostrando',of:'de',works:'imágenes',
        ctx:'Consulta sobre: ',ctxi:'Mencione este título en su mensaje.',
        demo:'El formulario todavía no está activo. Por ahora, escriba a Fernando por Instagram.',
        ok:'Gracias. Su mensaje fue enviado.',err:'No se pudo enviar el mensaje. Su texto sigue en el formulario; inténtelo de nuevo más tarde o escriba por Instagram.',
        req:'Complete nombre, correo válido y mensaje, y acepte el aviso de privacidad.',wait:'Enviando…',fast:'Un momento, por favor, y vuelva a enviar.'},
    en:{prev:'Previous image',next:'Next image',close:'Close',img:'Enlarged image',shown:'Showing',of:'of',works:'images',
        ctx:'Enquiry about: ',ctxi:'Please mention this title in your message.',
        demo:'The contact form is not active yet. For now, please write to Fernando on Instagram.',
        ok:'Thank you. Your message has been sent.',err:'The message could not be sent. Your text is still in the form; please try again later or write on Instagram.',
        req:'Please enter your name, a valid e-mail and a message, and accept the privacy note.',wait:'Sending…',fast:'One moment, please, then send again.'},
    de:{prev:'Vorheriges Bild',next:'Nächstes Bild',close:'Schließen',img:'Vergrößertes Bild',shown:'Angezeigt',of:'von',works:'Bildern',
        ctx:'Anfrage zu: ',ctxi:'Bitte nennen Sie diesen Titel in Ihrer Nachricht.',
        demo:'Das Kontaktformular ist noch nicht aktiv. Bitte schreiben Sie Fernando vorerst auf Instagram.',
        ok:'Danke. Ihre Nachricht wurde gesendet.',err:'Die Nachricht konnte nicht gesendet werden. Ihr Text bleibt im Formular; bitte später erneut versuchen oder auf Instagram schreiben.',
        req:'Bitte Name, gültige E-Mail und Nachricht angeben und den Datenschutzhinweis akzeptieren.',wait:'Wird gesendet …',fast:'Einen Moment bitte, dann erneut senden.'}
  }[L]||null;
  if(!TX)TX={};

  function ready(fn){if(D.readyState!=='loading')fn();else D.addEventListener('DOMContentLoaded',fn)}
  ready(function(){
    /* ---- language switch: keep page, query and #anchor; remember choice */
    D.querySelectorAll('.lang a[data-k]').forEach(function(a){
      a.addEventListener('click',function(e){
        try{localStorage.setItem(LS,a.getAttribute('data-k'))}catch(_){}
        var h=a.getAttribute('href');
        if(h&&h.indexOf('#')<0){e.preventDefault();location.href=h+location.search+location.hash}
      });
    });
    try{localStorage.setItem(LS,L)}catch(_){}

    /* ---- mobile menu: closed menu is hidden from tab order; Escape closes */
    var bg=D.querySelector('.burger'),nv=D.getElementById('nav'),mq=window.matchMedia('(max-width: 900px)');
    function setNav(open){
      if(!nv||!bg)return;
      nv.classList.toggle('open',open);bg.setAttribute('aria-expanded',open?'true':'false');
      if(mq.matches){ if(open)nv.removeAttribute('inert'); else nv.setAttribute('inert',''); }
      else nv.removeAttribute('inert');
    }
    if(nv&&bg){
      setNav(false);
      bg.addEventListener('click',function(){setNav(!nv.classList.contains('open'));if(nv.classList.contains('open')){var f=nv.querySelector('a');f&&f.focus()}});
      D.addEventListener('keydown',function(e){if(e.key==='Escape'&&nv.classList.contains('open')){setNav(false);bg.focus()}});
      nv.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){setNav(false)})});
      (mq.addEventListener?mq.addEventListener('change',function(){setNav(false)}):mq.addListener(function(){setNav(false)}));
    }

    /* ---- reveal (only enabled once JS runs; respects reduced motion) */
    var rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var rv=D.querySelectorAll('.reveal');
    if(!rm&&'IntersectionObserver' in window){
      H.classList.add('rv');
      var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.08,rootMargin:'0px 0px -5% 0px'});
      rv.forEach(function(r){io.observe(r)});
    }

    /* ---- archive filters with live count */
    var fb=D.querySelectorAll('.filters button'),cnt=D.getElementById('fcount');
    function count(){if(!cnt)return;var all=D.querySelectorAll('.mason .g'),v=D.querySelectorAll('.mason .g:not(.hide)');cnt.textContent=TX.shown+' '+v.length+' '+TX.of+' '+all.length+' '+TX.works}
    fb.forEach(function(b){b.addEventListener('click',function(){
      fb.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
      var f=b.getAttribute('data-f');
      D.querySelectorAll('.mason .g').forEach(function(a){var t=(a.getAttribute('data-tags')||'').split(' ');a.classList.toggle('hide',!(f==='all'||t.indexOf(f)>=0))});
      count();
    })});
    count();

    /* ---- lightbox (native <dialog>): focus moves in, Tab stays inside, focus returns to the opener */
    var lb=D.querySelector('dialog.lb');
    if(lb&&typeof lb.showModal==='function'){
      var im=lb.querySelector('img'),cap=lb.querySelector('.cap'),items=[],cur=0,opener=null;
      var bp=lb.querySelector('.p'),bn=lb.querySelector('.n'),bx=lb.querySelector('.x');
      function src(a){return a.getAttribute('data-src')||a.getAttribute('href')}
      function altOf(a){
        var t=a.getAttribute('data-alt');if(t)return t;
        var i=a.querySelector&&a.querySelector('img');if(i&&i.alt)return i.alt;
        var tmp=D.createElement('div');tmp.innerHTML=a.getAttribute('data-cap')||'';return (tmp.textContent||'').trim()||TX.img;
      }
      function show(i){
        var a=items[i];if(!a)return;cur=i;
        im.src=src(a);im.alt=altOf(a);
        cap.innerHTML=a.getAttribute('data-cap')||'';
        var many=items.length>1;bp.hidden=!many;bn.hidden=!many;
      }
      function close(){if(lb.open)lb.close()}
      lb.addEventListener('close',function(){im.removeAttribute('src');im.alt='';cap.innerHTML='';if(opener&&opener.focus)opener.focus();opener=null});
      D.addEventListener('click',function(e){
        var a=e.target.closest&&e.target.closest('[data-lb]');if(!a)return;
        e.preventDefault();opener=a;
        var grp=a.closest('.workpage')||a.closest('[data-lbgroup]')||D;
        items=Array.prototype.filter.call(grp.querySelectorAll('[data-lb]'),function(x){return !x.classList.contains('hide')&&!x.closest('.hide')});
        if(items.indexOf(a)<0)items=[a];
        show(items.indexOf(a));
        lb.showModal();bx.focus();
      });
      bx.addEventListener('click',close);
      bp.addEventListener('click',function(){show((cur-1+items.length)%items.length)});
      bn.addEventListener('click',function(){show((cur+1)%items.length)});
      lb.addEventListener('click',function(e){if(e.target===lb)close()});
      lb.addEventListener('keydown',function(e){
        if(e.key==='ArrowLeft'&&items.length>1){e.preventDefault();bp.click()}
        else if(e.key==='ArrowRight'&&items.length>1){e.preventDefault();bn.click()}
        else if(e.key==='Tab'){
          var f=Array.prototype.filter.call(lb.querySelectorAll('button,a[href]'),function(x){return !x.hidden&&x.offsetParent!==null});
          if(!f.length)return;var first=f[0],last=f[f.length-1];
          if(e.shiftKey&&D.activeElement===first){e.preventDefault();last.focus()}
          else if(!e.shiftKey&&D.activeElement===last){e.preventDefault();first.focus()}
        }
      });
    }

    /* ---- contact: prefill from ?tema=…&titulo=… */
    var qs=new URLSearchParams(location.search),tema=qs.get('tema'),titulo=(qs.get('titulo')||'').slice(0,140);
    var f=D.getElementById('contactform'),ctx=D.getElementById('inq-ctx');
    if(titulo&&ctx){ctx.textContent=TX.ctx+'«'+titulo+'». '+TX.ctxi;ctx.hidden=false}
    if(f){
      if(tema){var o=f.querySelector('option[data-k="'+tema.replace(/[^a-z]/g,'')+'"]');if(o)o.selected=true}
      if(titulo&&f.work)f.work.value=titulo;
    }

    /* ---- contact form (only when built with FORM_ACTIVE and config ACTIVE) */
    if(f){
      var C=window.SITE_CONFIG||{},t0=Date.now(),st=D.getElementById('fstatus'),busy=false;
      function say(k,cls){if(!st)return;st.textContent=TX[k];st.className='on '+(cls||'')}
      f.addEventListener('submit',function(e){
        e.preventDefault();
        if(busy)return;
        if(f._honey&&f._honey.value)return;
        if(!C.ACTIVE||f.hidden)return say('demo','demo');
        if(!f.name.value.trim()||!f.email.value.trim()||!f.email.checkValidity()||!f.message.value.trim()||!f.consent.checked)return say('req','err');
        if((Date.now()-t0)/1000<(typeof C.MIN_SECONDS==='number'?C.MIN_SECONDS:4))return say('fast','demo');
        var fd=new FormData(f);fd.delete('_honey');fd.delete('consent');
        fd.append('_subject','[fernandoperezmolinari.de] '+fd.get('topic'));
        fd.append('_captcha','false');fd.append('_template','table');
        fd.append('_replyto',fd.get('email'));
        var btn=f.querySelector('button[type=submit]');busy=true;if(btn)btn.disabled=true;f.setAttribute('aria-busy','true');say('wait','demo');
        var ac=('AbortController' in window)?new AbortController():null,tm=ac?setTimeout(function(){ac.abort()},C.TIMEOUT_MS||15000):0;
        fetch(C.FORM_ENDPOINT,{method:'POST',headers:{'Accept':'application/json'},body:fd,signal:ac?ac.signal:undefined})
          .then(function(r){if(!r.ok)throw new Error('http '+r.status);return r.json()})
          .then(function(j){
            if(!j||String(j.success)!=='true')throw new Error('not accepted');
            /* generic alerts only — no name, address or message text */
            var alertText='Nuevo mensaje en la web / New message on the website';
            if(C.NTFY_URL){fetch(C.NTFY_URL,{method:'POST',headers:{'Title':'fernandoperezmolinari.de','Tags':'incoming_envelope'},body:alertText}).catch(function(){})}
            if(C.CALLMEBOT_APIKEY&&C.CALLMEBOT_PHONE){
              var u='https://api.callmebot.com/whatsapp.php?phone='+encodeURIComponent(C.CALLMEBOT_PHONE)+'&text='+encodeURIComponent(alertText)+'&apikey='+encodeURIComponent(C.CALLMEBOT_APIKEY);
              var img=new Image(); img.src=u; /* image ping: request still goes out if CORS would block fetch */
            }
            f.reset();say('ok','ok');
          })
          .catch(function(){say('err','err')})
          .then(function(){clearTimeout(tm);busy=false;if(btn)btn.disabled=false;f.removeAttribute('aria-busy')});
      });
    }

    /* ---- pointer light (decorative; off with reduced motion) */
    if(!rm&&window.matchMedia('(hover: hover)').matches){D.addEventListener('pointermove',function(e){H.style.setProperty('--mx',e.clientX+'px');H.style.setProperty('--my',e.clientY+'px')},{passive:true})}
  });
})();
