(() => {
  const root=document.querySelector('.ig-system');
  if(!root)return;
  const modes={
    media:{inputs:['Тема и первоисточники','Факты и материалы','Правила вашей линии'],outputs:['Карусель с новостями','Вертикальный ролик','Файл и версии выпуска'],brief:'Отобрать сюжет и собрать свой выпуск.',explanation:'Источник и исходные материалы связаны с выпуском. Форматы готовятся под выбранные площадки.'},
    goods:{inputs:['Товар и его аудитория','Референсы и углы подачи','Свойства продукта и права'],outputs:['Предметный креатив','Рекламный ролик','Версии для тестирования'],brief:'Превратить свойства товара в понятную визуальную историю.',explanation:'Товар, аудитория, хук и доказательство задают сценарий креатива. Готовые варианты можно сравнивать по своей гипотезе.'},
    story:{inputs:['Герой и замысел','События и раскадровка','Внешность, голос и стиль'],outputs:['Ключевые кадры истории','Озвученная серия','Видео и исходники'],brief:'Сохранить героя и подачу от сцены к сцене.',explanation:'Референсы героя, последовательность сцен и выбранный голос относятся к одной истории. Перед выпуском проверяется целостность результата.'}
  };
  root.querySelectorAll('[data-ig-mode]').forEach(button=>button.addEventListener('click',()=>{
    const mode=modes[button.dataset.igMode];
    root.querySelectorAll('[data-ig-mode]').forEach(item=>item.setAttribute('aria-pressed',String(item===button)));
    root.querySelectorAll('[data-ig-input]').forEach((item,i)=>item.textContent=mode.inputs[i]);
    root.querySelectorAll('[data-ig-output]').forEach((item,i)=>item.textContent=mode.outputs[i]);
    root.querySelector('[data-ig-brief]').textContent=mode.brief;
    root.querySelector('[data-ig-explanation]').textContent=mode.explanation;
  }));
})();
