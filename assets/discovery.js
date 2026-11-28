(function(){
  "use strict";

  var data={
    videos:[
      {title:"Ночной город как герой истории",niche:"Истории",platform:"tiktok",days:2,views:840000,xfactor:12.4,velocity:18600,duration:"0:34",image:"assets/product/trend-city.webp",desc:"Хук через контраст: пустая улица, один вопрос и быстрый переход к развязке.",hook:"Вопрос в первые 2 секунды"},
      {title:"Почему этот дизайн хочется потрогать",niche:"Дизайн",platform:"instagram",days:5,views:415000,xfactor:8.7,velocity:9400,duration:"0:27",image:"assets/product/product-design.webp",desc:"Макро-деталь, тактильный звук и три коротких доказательства вместо длинного обзора.",hook:"Макро + ASMR-паттерн"},
      {title:"История в трёх кинематографичных сценах",niche:"Сторителлинг",platform:"youtube",days:8,views:690000,xfactor:7.9,velocity:7200,duration:"0:43",image:"assets/product/story-cinema.webp",desc:"Сначала финальный кадр, затем причина и возврат к началу — простая петля удержания.",hook:"Финал показывают первым"},
      {title:"До и после: рабочее место за минуту",niche:"Дом",platform:"instagram",days:3,views:326000,xfactor:6.8,velocity:8100,duration:"0:31",image:"assets/product/product-design.webp",desc:"Понятная трансформация, фиксированная камера и акцент на одном заметном изменении.",hook:"Результат до объяснения"},
      {title:"Что камера видит ночью",niche:"Технологии",platform:"tiktok",days:14,views:920000,xfactor:5.6,velocity:4700,duration:"0:39",image:"assets/product/trend-city.webp",desc:"POV-тест с нарастающей сложностью и визуальным сравнением в одном кадре.",hook:"Тест с мгновенной ставкой"},
      {title:"Один факт меняет весь сюжет",niche:"Образование",platform:"youtube",days:23,views:510000,xfactor:4.9,velocity:2600,duration:"0:46",image:"assets/product/story-cinema.webp",desc:"Объяснение строится вокруг одного контринтуитивного факта и короткой визуальной метафоры.",hook:"Неожиданный факт"}
    ],
    niches:[
      {title:"Тихий урбанизм",niche:"Город",platform:"tiktok",days:6,views:1280000,xfactor:11.2,velocity:14400,duration:"рост",image:"assets/product/trend-city.webp",desc:"Ночные маршруты, локальные детали и микроистории без ведущего в кадре.",hook:"+38% к условной выборке"},
      {title:"Предметный минимализм",niche:"Дизайн",platform:"instagram",days:12,views:760000,xfactor:8.1,velocity:7600,duration:"рост",image:"assets/product/product-design.webp",desc:"Тактильные крупные планы, спокойный монтаж и понятная польза предмета.",hook:"3 повторяющиеся механики"},
      {title:"Микро-документалки",niche:"Истории",platform:"youtube",days:21,views:940000,xfactor:7.2,velocity:5200,duration:"стабильно",image:"assets/product/story-cinema.webp",desc:"Один герой, один конфликт и развязка за 40–60 секунд.",hook:"Удержание через сюжет"},
      {title:"Дом без идеальной картинки",niche:"Дом",platform:"instagram",days:27,views:420000,xfactor:5.9,velocity:3100,duration:"рост",image:"assets/product/product-design.webp",desc:"Честные бытовые решения и демонстрация процесса вместо глянцевого результата.",hook:"UGC-интонация"},
      {title:"Полевые тесты гаджетов",niche:"Технологии",platform:"tiktok",days:38,views:680000,xfactor:5.1,velocity:2800,duration:"стабильно",image:"assets/product/trend-city.webp",desc:"Проверка одного обещания продукта в реальной, немного экстремальной ситуации.",hook:"Обещание → проверка"},
      {title:"Объяснение через кино",niche:"Образование",platform:"youtube",days:74,views:390000,xfactor:3.8,velocity:1200,duration:"долгоигр.",image:"assets/product/story-cinema.webp",desc:"Сложная идея раскладывается на знакомую сцену, аналогию и короткий вывод.",hook:"Визуальная аналогия"}
    ],
    goods:[
      {title:"Наушники: тест в шумном городе",niche:"Электроника",platform:"tiktok",days:4,views:570000,xfactor:9.6,velocity:11200,duration:"UGC",image:"assets/product/trend-city.webp",desc:"Товар появляется в реальном сценарии: проблема, момент проверки, слышимый результат.",hook:"Проблема → живой тест"},
      {title:"Крем: текстура вместо обещаний",niche:"Косметика",platform:"instagram",days:9,views:340000,xfactor:7.4,velocity:6300,duration:"UGC",image:"assets/product/product-design.webp",desc:"Макро, рука в кадре и конкретное ощущение — без недоказуемых заявлений.",hook:"Тактильное доказательство"},
      {title:"Кофеварка: утро одним дублем",niche:"Дом",platform:"youtube",days:16,views:610000,xfactor:6.7,velocity:3900,duration:"обзор",image:"assets/product/story-cinema.webp",desc:"Мини-сюжет показывает продукт в контексте, а характеристики встроены в действие.",hook:"Рутина → результат"},
      {title:"Лампа: комната до и после",niche:"Интерьер",platform:"instagram",days:6,views:290000,xfactor:6.1,velocity:5800,duration:"до/после",image:"assets/product/product-design.webp",desc:"Одинаковый ракурс и смена атмосферы дают понятный визуальный аргумент.",hook:"Контраст одним кадром"},
      {title:"Рюкзак: что входит на самом деле",niche:"Одежда",platform:"tiktok",days:31,views:455000,xfactor:5.3,velocity:2300,duration:"демо",image:"assets/product/trend-city.webp",desc:"Быстрая раскладка вещей, POV и финальная проверка на человеке.",hook:"Список превращён в действие"},
      {title:"Миска для питомца: честный UGC",niche:"Зоотовары",platform:"youtube",days:62,views:210000,xfactor:4.2,velocity:900,duration:"UGC",image:"assets/product/story-cinema.webp",desc:"Реакция питомца, простой контекст использования и короткий вывод владельца.",hook:"Реакция вместо тезиса"}
    ]
  };
  var labels={tiktok:"TikTok",instagram:"Instagram",youtube:"YouTube"};
  var tabNames={videos:"примеров",niches:"ниш",goods:"товарных механик"};
  var help={videos:"X-сигнал здесь иллюстрирует отклонение от условного обычного результата автора; скорость показывает темп набора.",niches:"Сравнивайте условную силу сигнала, скорость и размер выборки — не только абсолютные просмотры.",goods:"Товарные примеры показывают механику креатива: UGC, демонстрацию, до/после и тест в контексте."};

  function init(root){
    var form=root.querySelector("[data-ds-filters]");
    var results=root.querySelector("[data-ds-results]");
    var empty=root.querySelector("[data-ds-empty]");
    var count=root.querySelector("[data-ds-count]");
    var countLabel=root.querySelector("[data-ds-count-label]");
    var nicheSelect=root.querySelector("[data-ds-niche]");
    var current="videos";var visibleItems=[];

    function compact(n){if(n>=1000000)return (n/1000000).toFixed(n>=10000000?0:1).replace(".0","")+"M";if(n>=1000)return Math.round(n/1000)+"K";return String(n);}
    function safe(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[c];});}
    function optionNiches(){
      var active=nicheSelect.value;
      var values=data[current].map(function(x){return x.niche;}).filter(function(x,i,a){return a.indexOf(x)===i;}).sort();
      nicheSelect.innerHTML='<option value="all">Все ниши</option>'+values.map(function(x){return '<option value="'+safe(x)+'">'+safe(x)+'</option>';}).join("");
      if(values.indexOf(active)>-1)nicheSelect.value=active;
    }
    function values(){var out={};new FormData(form).forEach(function(v,k){out[k]=String(v);});return out;}
    function card(item,index){
      var velocity=item.velocity>=1000?"+"+compact(item.velocity)+"/ч":"+"+item.velocity+"/ч";
      var metricOne=current==="niches"?"Сигнал":"X-сигнал";
      var action=current==="goods"?"В сценарий":(current==="niches"?"Исследовать":"Разобрать");
      return '<article class="ds-card"><div class="ds-card-media"><img src="'+safe(item.image)+'" alt="" loading="lazy" width="640" height="360"><span class="ds-rank">'+(index+1)+'</span><span class="ds-platform">'+labels[item.platform]+'</span><span class="ds-duration">'+safe(item.duration)+'</span></div><div class="ds-card-body"><div class="ds-card-meta"><span>'+safe(item.niche)+'</span><i></i><span>'+item.days+' дн.</span></div><h3>'+safe(item.title)+'</h3><p class="ds-card-desc">'+safe(item.desc)+'</p><div class="ds-metrics"><span>'+metricOne+'<strong>'+item.xfactor.toFixed(1)+'×</strong></span><span>Темп<strong>'+velocity+'</strong></span><span>Выборка<strong>'+compact(item.views)+'</strong></span></div><div class="ds-card-footer"><span class="ds-card-hook" title="'+safe(item.hook)+'">'+safe(item.hook)+'</span><button type="button" class="ds-card-action" data-ds-detail="'+index+'">Пример разбора</button></div></div></article>';
    }
    var detail=document.createElement("dialog");detail.className="ds-detail";detail.setAttribute("aria-label","Пример разбора");root.appendChild(detail);
    root.addEventListener("click",function(event){var button=event.target.closest("[data-ds-detail]");if(!button)return;var item=visibleItems[Number(button.getAttribute("data-ds-detail"))];if(!item)return;detail.innerHTML='<button type="button" class="ds-detail-close">Закрыть</button><p class="ds-eyebrow">Демонстрационный разбор</p><h3>'+safe(item.title)+'</h3><img src="'+safe(item.image)+'" alt="Иллюстрация концепции"><h4>Хук</h4><p>'+safe(item.hook)+'</p><h4>Механика подачи</h4><p>'+safe(item.desc)+'</p><h4>Ваш следующий шаг</h4><p>Выберите собственные факты и материалы, опишите сцены и адаптируйте подачу под свою линию в WERSTAK.</p>';detail.querySelector('button').addEventListener('click',function(){detail.close();});detail.showModal();});
    function render(){
      var f=values();var q=(f.query||"").trim().toLocaleLowerCase("ru");var period=f.period==="all"?Infinity:Number(f.period);
      var list=data[current].filter(function(x){
        var hay=(x.title+" "+x.niche+" "+x.desc+" "+x.hook).toLocaleLowerCase("ru");
        return (!q||hay.indexOf(q)>-1)&&(f.platform==="all"||x.platform===f.platform)&&(f.niche==="all"||x.niche===f.niche)&&x.days<=period;
      });
      list.sort(function(a,b){if(f.sort==="fresh")return a.days-b.days;if(f.sort==="views")return b.views-a.views;if(f.sort==="velocity")return b.velocity-a.velocity;return b.xfactor-a.xfactor;});
      visibleItems=list;results.innerHTML=list.map(card).join("");results.hidden=!list.length;empty.hidden=!!list.length;count.textContent=String(list.length);countLabel.textContent=tabNames[current]+" найдено";root.querySelector("[data-ds-help]").textContent=help[current];
    }
    function reset(){form.elements.query.value="";form.elements.platform.value="all";form.elements.period.value="30";form.elements.sort.value="xfactor";nicheSelect.value="all";render();}
    function selectTab(button){
      current=button.getAttribute("data-ds-tab");root.querySelectorAll("[data-ds-tab]").forEach(function(x){var on=x===button;x.classList.toggle("is-active",on);x.setAttribute("aria-selected",on?"true":"false");x.tabIndex=on?0:-1;});
      results.setAttribute("aria-labelledby",button.id);optionNiches();render();
    }
    root.querySelectorAll("[data-ds-tab]").forEach(function(button){
      button.addEventListener("click",function(){selectTab(button);});
      button.addEventListener("keydown",function(event){if(event.key!=="ArrowRight"&&event.key!=="ArrowLeft"&&event.key!=="Home"&&event.key!=="End")return;event.preventDefault();var tabs=Array.prototype.slice.call(root.querySelectorAll("[data-ds-tab]"));var i=tabs.indexOf(button);if(event.key==="Home")i=0;else if(event.key==="End")i=tabs.length-1;else i=(i+(event.key==="ArrowRight"?1:-1)+tabs.length)%tabs.length;tabs[i].focus();selectTab(tabs[i]);});
    });
    form.addEventListener("submit",function(event){event.preventDefault();render();});form.addEventListener("input",render);form.addEventListener("change",render);form.addEventListener("reset",function(){window.setTimeout(function(){nicheSelect.value="all";render();},0);});root.querySelector("[data-ds-empty-reset]").addEventListener("click",reset);
    optionNiches();render();
  }
  function boot(){document.querySelectorAll("[data-ds-root]").forEach(init);}
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot);else boot();
})();
