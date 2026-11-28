/* Presentation interactions only. No access to accounts, jobs or production state. */
(() => {
  const tabs = [...document.querySelectorAll('[data-demo-tab]')];
  const panels = [...document.querySelectorAll('[data-demo-panel]')];
  function selectTab(tab, focus = false) {
    tabs.forEach(item => {const active=item===tab;item.setAttribute('aria-selected',String(active));item.tabIndex=active?0:-1;});
    panels.forEach(panel => {panel.hidden=panel.id!==tab.getAttribute('aria-controls');});
    if(focus)tab.focus();
  }
  tabs.forEach((tab,index)=>{
    tab.addEventListener('click',()=>selectTab(tab));
    tab.addEventListener('keydown',event=>{
      const move={ArrowRight:1,ArrowLeft:-1,ArrowDown:1,ArrowUp:-1}[event.key];
      const target=move?tabs[(index+move+tabs.length)%tabs.length]:event.key==='Home'?tabs[0]:event.key==='End'?tabs.at(-1):null;
      if(target){event.preventDefault();selectTab(target,true);}
    });
  });
  const compact=window.matchMedia('(max-width:900px)');
  const orientation=()=>document.querySelector('[aria-label="Этапы работы"]')?.setAttribute('aria-orientation',compact.matches?'horizontal':'vertical');
  orientation();compact.addEventListener('change',orientation);

  const music=document.querySelector('#ambient-audio');
  const narration=document.querySelector('#narration-audio');
  const video=document.querySelector('#hero-video');
  const videoPlay=document.querySelector('[data-play-demo]');
  const musicButton=document.querySelector('[data-music-toggle]');
  const narrationButton=document.querySelector('[data-narration-toggle]');
  const slider=document.querySelector('[data-music-volume]');
  const status=document.querySelector('[data-sound-status]');
  if(!music||!narration||!musicButton||!narrationButton)return;
  let level=.16;
  let preference='on';
  try{preference=localStorage.getItem('mw-sound-preference')||'on';}catch{}
  const announce=text=>{if(status)status.textContent=text;};
  const duck=()=>{music.volume=(!narration.paused||(video&&!video.paused))?Math.min(level,.025):level;};
  const musicState=()=>{const playing=!music.paused;musicButton.setAttribute('aria-pressed',String(playing));musicButton.textContent=playing?'Музыка включена':'Включить музыку';};
  const narrationState=()=>{const playing=!narration.paused;narrationButton.setAttribute('aria-pressed',String(playing));narrationButton.textContent=playing?'Пауза рассказа':'Рассказ · 30 с';duck();};
  music.volume=level;narration.volume=.85;
  async function startMusic(){try{await music.play();announce('Фоновая музыка включена');}catch{announce('Нажмите «Включить музыку», чтобы начать воспроизведение');}musicState();duck();}
  musicButton.addEventListener('click',async()=>{
    if(music.paused){preference='on';await startMusic();}
    else{music.pause();preference='off';announce('Фоновая музыка выключена');}
    try{localStorage.setItem('mw-sound-preference',preference);}catch{}
    musicState();
  });
  narrationButton.addEventListener('click',async()=>{
    if(!narration.paused){narration.pause();return;}
    if(video&&!video.paused)video.pause();
    try{await narration.play();announce('Рассказ о продукте, около тридцати секунд');}
    catch{announce('Рассказ не удалось загрузить. Попробуйте позже.');}
    narrationState();
  });
  slider?.addEventListener('input',()=>{level=Number(slider.value)/100;duck();});
  ['play','pause','ended'].forEach(event=>{music.addEventListener(event,musicState);narration.addEventListener(event,narrationState);});
  if(video&&videoPlay){
    videoPlay.addEventListener('click',async()=>{narration.pause();video.controls=true;try{await video.play();videoPlay.hidden=true;}catch{videoPlay.hidden=true;announce('Используйте управление видеоплеера, чтобы начать просмотр.');}});
  }
  if(video){
    video.addEventListener('play',()=>{narration.pause();if(videoPlay)videoPlay.hidden=true;duck();});
    video.addEventListener('pause',duck);
    video.addEventListener('ended',()=>{if(videoPlay){video.controls=false;videoPlay.hidden=false;}duck();});
  }
  // Honor the requested ambient entrance where the browser allows audible autoplay.
  // A blocked attempt leaves a visible user-controlled play button; no autoplay bypass.
  if(preference==='on')startMusic();
  document.addEventListener('visibilitychange',()=>{if(document.hidden){music.pause();narration.pause();video?.pause();}});
})();
