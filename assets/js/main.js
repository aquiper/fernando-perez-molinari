(function(){
  var D=document,H=D.documentElement,LS='fpm-lang',LANGS=['es','en','de'];
  function setLang(l,save){
    if(LANGS.indexOf(l)<0)l='es';
    H.setAttribute('data-lang',l);H.setAttribute('lang',l);
    if(save){try{localStorage.setItem(LS,l)}catch(e){}}
    D.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===l)});
    var b=D.body;if(b&&b.dataset['t'+l])D.title=b.dataset['t'+l];
    var d=b&&b.dataset['d'+l];
    if(d){
      var md=D.querySelector('meta[name="description"]');if(md)md.setAttribute('content',d);
      var ogd=D.querySelector('meta[property="og:description"]');if(ogd)ogd.setAttribute('content',d);
      var twd=D.querySelector('meta[name="twitter:description"]');if(twd)twd.setAttribute('content',d);
    }
    var tit=b&&b.dataset['t'+l];
    if(tit){
      var ogt=D.querySelector('meta[property="og:title"]');if(ogt)ogt.setAttribute('content',tit);
      var twt=D.querySelector('meta[name="twitter:title"]');if(twt)twt.setAttribute('content',tit);
    }
    var loc={es:'es_ES',en:'en_US',de:'de_DE'}[l];
    var ogl=D.querySelector('meta[property="og:locale"]');if(ogl&&loc)ogl.setAttribute('content',loc);
    D.querySelectorAll('[data-ph-'+l+']').forEach(function(e){e.placeholder=e.getAttribute('data-ph-'+l)});
    D.querySelectorAll('option[data-'+l+']').forEach(function(o){o.textContent=o.getAttribute('data-'+l)});
    D.querySelectorAll('[data-al-'+l+']').forEach(function(e){e.setAttribute('aria-label',e.getAttribute('data-al-'+l))});
  }
  window.__setLang=setLang;
  D.addEventListener('DOMContentLoaded',function(){
    setLang(H.getAttribute('data-lang')||'es',false);
    D.querySelectorAll('.lang button').forEach(function(b){b.addEventListener('click',function(){setLang(b.dataset.k,true)})});
    var bg=D.querySelector('.burger'),nv=D.querySelector('nav.main');
    if(bg)bg.addEventListener('click',function(){var on=nv.classList.toggle('open');bg.setAttribute('aria-expanded',on?'true':'false')});
    nv&&nv.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){nv.classList.remove('open')})});
    /* light that follows the cursor */
    var mm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(!mm){D.addEventListener('pointermove',function(e){H.style.setProperty('--mx',e.clientX+'px');H.style.setProperty('--my',e.clientY+'px')},{passive:true})}
    /* reveal */
    var rv=D.querySelectorAll('.reveal');
    if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});rv.forEach(function(r){io.observe(r)})}else rv.forEach(function(r){r.classList.add('in')});
    /* gallery filter */
    var fb=D.querySelectorAll('.filters button');
    fb.forEach(function(b){b.addEventListener('click',function(){
      fb.forEach(function(x){x.setAttribute('aria-pressed',x===b)});
      var f=b.dataset.f;
      D.querySelectorAll('.mason a.g').forEach(function(a){var t=(a.dataset.tags||'').split(' ');a.classList.toggle('hide',!(f==='all'||t.indexOf(f)>=0))});
    })});
    /* lightbox */
    var lb=D.querySelector('.lb'),items=[],cur=0;
    function show(i){
      var a=items[i];if(!a)return;cur=i;
      lb.querySelector('img').src=a.getAttribute('href');
      lb.querySelector('.cap').innerHTML=a.getAttribute('data-cap')||'';
      lb.classList.add('on');lb.setAttribute('aria-hidden','false');
    }
    function hide(){lb.classList.remove('on');lb.setAttribute('aria-hidden','true');lb.querySelector('img').src='';lb.querySelector('img').alt=''}
    if(lb){
      D.querySelectorAll('[data-lb]').forEach(function(a){a.addEventListener('click',function(e){
        e.preventDefault();
        var grp=a.closest('[data-lbgroup]')||D;
        items=Array.prototype.filter.call(grp.querySelectorAll('[data-lb]'),function(x){return !x.classList.contains('hide')});
        show(items.indexOf(a));
      })});
      lb.querySelector('.x').onclick=hide;
      lb.querySelector('.p').onclick=function(){show((cur-1+items.length)%items.length)};
      lb.querySelector('.n').onclick=function(){show((cur+1)%items.length)};
      lb.addEventListener('click',function(e){if(e.target===lb)hide()});
      D.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')hide();if(e.key==='ArrowLeft')lb.querySelector('.p').click();if(e.key==='ArrowRight')lb.querySelector('.n').click()});
    }
    /* contact form */
    var f=D.getElementById('contactform');
    if(f){
      var t0=Date.now(),st=D.getElementById('fstatus');
      var M={
        demo:{es:'Formulario en modo demostración: todavía no está conectado. Cuando Fernando lo apruebe, tu mensaje le llegará por correo y como aviso a su teléfono.',en:'Form in demo mode: not connected yet. Once Fernando approves it, your message will reach him by e-mail and as a notification on his phone.',de:'Formular im Demo-Modus: noch nicht verbunden. Sobald Fernando zustimmt, erreicht ihn deine Nachricht per E-Mail und als Benachrichtigung auf dem Handy.'},
        ok:{es:'¡Gracias! Tu mensaje fue enviado. Fernando te responderá pronto.',en:'Thank you! Your message was sent. Fernando will reply soon.',de:'Danke! Deine Nachricht wurde gesendet. Fernando antwortet bald.'},
        err:{es:'No se pudo enviar. Inténtalo de nuevo más tarde.',en:'Could not send. Please try again later.',de:'Senden fehlgeschlagen. Bitte später erneut versuchen.'},
        req:{es:'Completa nombre, correo y mensaje y acepta la privacidad.',en:'Please fill in name, e-mail and message and accept the privacy note.',de:'Bitte Name, E-Mail und Nachricht ausfüllen und den Datenschutz akzeptieren.'},
        wait:{es:'Un momento…',en:'One moment…',de:'Einen Moment …'}
      };
      function say(k,cls){var l=H.getAttribute('data-lang')||'es';st.textContent=M[k][l];st.className='on '+cls}
      f.addEventListener('submit',function(e){
        e.preventDefault();
        var C=window.SITE_CONFIG||{};
        if(f._honey&&f._honey.value)return;
        if((Date.now()-t0)/1000<(C.MIN_SECONDS||4))return say('wait','demo');
        if(!C.ACTIVE)return say('demo','demo');
        if(!f.name.value.trim()||!f.email.checkValidity()||!f.message.value.trim()||!f.consent.checked)return say('req','err');
        var fd=new FormData(f);
        var name=fd.get('name'),topic=fd.get('topic'),msg=fd.get('message');
        fd.append('_subject','[Web Fernando Pérez Molinari] '+topic+' — '+name);
        fd.append('_captcha','false');fd.append('_template','table');
        fd.append('_replyto',fd.get('email'));
        say('wait','demo');
        var mail=fetch(C.FORM_ENDPOINT,{method:'POST',headers:{'Accept':'application/json'},body:fd}).then(function(r){if(!r.ok)throw 0;return r.json()});
        var push=C.NTFY_URL?fetch(C.NTFY_URL,{method:'POST',headers:{'Title':'Nuevo mensaje en tu web','Priority':'high','Tags':'incoming_envelope'},body:name+' ('+fd.get('email')+') — '+topic+': '+String(msg).slice(0,300)}).catch(function(){}):Promise.resolve();
        Promise.all([mail,push]).then(function(){f.reset();say('ok','ok')}).catch(function(){say('err','err')});
      });
    }
  });
})();
