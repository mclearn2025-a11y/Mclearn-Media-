/* The front page scene: the tour bus drives past every school. Art comes from tour-art.js, without the 3-D pictures, so it is light. */
(function(){
  __ART__
  var D=JSON.parse(document.getElementById('campus').textContent),$=function(q){return document.querySelector(q)};
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
  var ground=r(-3,452,806,120,'#4b3a44')+r(-3,452,806,16,'#5f8f5a')+r(-3,468,806,13,'#f0d9c8')+[40,200,360,520,680].map(function(x){return r(x,520,80,7,'#ffd36e','rx="3"')}).join('');
  var tile=function(k){return '<svg viewBox="0 60 800 500" aria-hidden="true">'+ground+ART[k]()+(k==='intro'?'<g class="guidebox" transform="translate(300 474) scale(.82)">'+GUIDE.replace('id="guide"','')+'</g>':'')+'</svg>'};
  var ids=D.map(function(d){return d.id}),world=$('.world'),scene=$('.scene'),n=ids.length;
  world.innerHTML=ids.slice(-2).concat(ids,ids.slice(0,4)).map(tile).join('');
  $('.far').innerHTML='<svg viewBox="0 0 4200 500" aria-hidden="true">'+Array.from({length:9},function(_,i){var x=i*520-200;return p('M'+x+' 500V420Q'+(x+190)+' '+(210-(i%3)*34)+' '+(x+420)+' 420V500z','#a63f58')+p('M'+(x+220)+' 500V430Q'+(x+420)+' '+(286+(i%2)*26)+' '+(x+660)+' 430V500z','#8a2f49')}).join('')+'</svg>';
  $('.busbox').innerHTML='<svg viewBox="20 20 610 180" aria-hidden="true">'+BUS.replace('scale(.47)','scale(1)')+'</svg>';
  document.querySelectorAll('.stops .pic,.news .pic').forEach(function(a){a.innerHTML='<svg viewBox="108 50 580 420" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'+ground+ART[a.dataset.k]()+'</svg>'});
  var led=$('#led'),line=$('#now'),pause=$('#pause'),say=$('#say'),audio=null,cur=-1,w=function(){return scene.offsetHeight*1.6};
  /* Position is counted in stops, so a turned phone or a new text size never loses its place. */
  var pos=0,last=0,run=false,held=false,talking=false,seen=true,wait=0;
  function put(){var W=w();world.style.transform='translate3d('+(-pos*W)+'px,0,0)';$('.far').style.transform='translate3d('+(-(pos*W*.16))+'px,0,0)';
    var i=Math.round(pos)%n;if(i!==cur){cur=i;var d=D[i];led.textContent=d.led;led.setAttribute('font-size',d.led.length>13?26:31);if(!talking)name()}}
  function name(){var d=D[cur];line.innerHTML=cur?'<b>'+d.name+'</b><br>'+d.hook+' <a href="./#schools/'+d.id+'">Step inside<span class="sr"> '+d.name+'</span></a>':'<b>Welcome to campus.</b><br>Ten schools are just down the road.'}
  function step(t){if(!run)return;var dt=Math.min(60,t-last);last=t;if(wait>0)wait-=dt;else{var f=pos-Math.round(pos),slow=Math.abs(f)<.07?.45:1;pos+=dt/8200*slow;if(pos>=n)pos-=n;put()}scene.classList.toggle('go',wait<=0);requestAnimationFrame(step)}
  function set(){var r0=run;run=!held&&!talking&&seen&&!document.hidden;scene.classList.toggle('go',run);pause.textContent=held?'Drive on':'Stop the bus';if(run&&!r0){last=performance.now();requestAnimationFrame(step)}}
  pause.onclick=function(){held=!held;if(talking)quiet();set()};
  function quiet(){talking=false;if(audio)audio.pause();scene.classList.remove('talk');say.textContent='Hear the welcome';name()}
  say.onclick=function(){if(talking){quiet();set();return}var V=JSON.parse(document.getElementById('hello').textContent);if(!audio){audio=new Audio('tour/'+V.f);audio.ontimeupdate=function(){if(!talking)return;var i=0;V.tm.forEach(function(x,k){if(audio.currentTime>=x[0]-.1)i=k});if(line.textContent!==V.t[i])line.textContent=V.t[i]};audio.onended=function(){quiet();wait=700;held=false;set()}}
    talking=true;pos=0;put();audio.currentTime=0;line.textContent=V.t[0];stopClips();audio.play().then(function(){scene.classList.add('talk')},function(){quiet();set();line.textContent='The sound could not play here. Take the full tour to hear the guide.'});say.textContent='Stop the voice';set()};
  /* Song clips */
  var A=null,B=null;function stopClips(){if(A){A.pause();B.setAttribute('aria-pressed','false');B.querySelector('path').setAttribute('d','M7 4l13 8-13 8z')}}
  document.querySelectorAll('.clip').forEach(function(b){b.onclick=function(){if(b===B&&A&&!A.paused){stopClips();return}stopClips();if(talking){quiet();set()}if(b!==B){A=new Audio(b.dataset.src);B=b;var me=A;A.ontimeupdate=function(){b.querySelector('em').style.width=(me.currentTime/(me.duration||45)*100)+'%'};A.onended=function(){stopClips();b.querySelector('em').style.width=0}}A.play().then(function(){b.setAttribute('aria-pressed','true');b.querySelector('path').setAttribute('d','M6 4h4v16H6zM14 4h4v16h-4z')},function(){b.querySelector('small').textContent='This song could not play here.'})}});
  put();name();if(still)held=true;else{scene.classList.add('arrive');requestAnimationFrame(function(){requestAnimationFrame(function(){scene.classList.remove('arrive');scene.classList.add('go')})});wait=3600}
  if(window.IntersectionObserver)new IntersectionObserver(function(e){seen=e[0].isIntersecting;set()}).observe(scene);
  document.addEventListener('visibilitychange',set);addEventListener('resize',put);addEventListener('mclearn-access',function(e){if(e.detail&&e.detail.calm){held=true;set()}setTimeout(put,150)});set();
})();
