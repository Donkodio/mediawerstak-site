(() => {
 const query=document.querySelector('#sp-query'),answers=document.querySelector('[data-sp-answers]');
 if(!query||!answers)return;
 const entries=[
  {tags:['установ','windows','mac','linux','скачат'],title:'Установка на компьютер',answer:'Для текущей локальной сборки нужны Python 3.12 или новее и FFmpeg. Mac Apple Silicon, Linux и Windows через Ubuntu/WSL описаны на странице установки.',href:'download.html'},
  {tags:['модел','голос','озвуч','мощност','gpu','аренд'],title:'Модели и вычисления',answer:'Начните с задачи и образца результата. Для локальной модели нужно проверить память, движок и место на диске. Мощности MediaWerstak подбираются по запросу.',href:'compute.html'},
  {tags:['mcp','интеграц','ассистент'],title:'Подключение по MCP',answer:'Собственный MCP-интерфейс MediaWerstak запланирован. Публичное подключение пока не открыто. На странице интеграций описаны первые сценарии и способ обсудить подключение.',href:'integrations.html'},
  {tags:['ошиб','сборк','генерац','завис','задан'],title:'Задание не завершилось',answer:'Сохраните номер задания, время и текст ошибки. Укажите, какой результат ожидали. Подготовьте обращение ниже — это поможет оператору найти причину.',href:'#request'},
  {tags:['публикац','постинг','дубл','отправ'],title:'Проверка публикации',answer:'Проверьте историю и целевой аккаунт. Если результат отправки неизвестен, сначала нужна сверка, чтобы повтор не создал дубль. Передайте оператору номер задания и доступный результат.',href:'help.html'},
  {tags:['вход','кабинет','парол','доступ','1033'],title:'Не открывается кабинет',answer:'Запишите адрес страницы и сообщение об ошибке. Если проблема повторяется, подготовьте обращение с датой и временем. Пароль в обращение добавлять не нужно.',href:'#request'},
  {tags:['оплат','тариф','подпис','счет','счёт'],title:'Оплата и состав подключения',answer:'Условия зависят от выбранного варианта работы. Состав, поддержку и расходы генераций согласуем перед подключением.',href:'delivery.html'}
 ];
 function search(){
  const tokens=query.value.toLocaleLowerCase('ru').split(/[^\p{L}\p{N}]+/u).filter(t=>t.length>2);
  const matches=entries.map(e=>({e,score:e.tags.reduce((sum,tag)=>sum+tokens.filter(t=>t.includes(tag)||tag.includes(t)).length,0)})).filter(x=>x.score).sort((a,b)=>b.score-a.score).slice(0,3);
  answers.replaceChildren();
  if(!matches.length){const p=document.createElement('p');p.textContent=tokens.length?'Не нашлось точной инструкции. Опишите проблему ниже или свяжитесь с оператором.':'Выберите тему или напишите вопрос.';answers.append(p);return;}
  matches.forEach(({e})=>{const article=document.createElement('article'),h=document.createElement('h3'),p=document.createElement('p'),a=document.createElement('a');h.textContent=e.title;p.textContent=e.answer;a.href=e.href;a.className='ip-link';a.textContent='Открыть следующий шаг';article.append(h,p,a);answers.append(article);});
 }
 document.querySelector('[data-sp-search]').addEventListener('click',search);
 query.addEventListener('keydown',e=>{if(e.key==='Enter'){e.preventDefault();search();}});
 document.querySelectorAll('[data-sp-topic]').forEach(b=>b.addEventListener('click',()=>{query.value=b.dataset.spTopic;search();}));
 const form=document.querySelector('[data-sp-request]'),prepared=form.querySelector('[data-sp-prepared]'),status=form.querySelector('[data-sp-status]');
 form.addEventListener('submit',event=>{event.preventDefault();if(!form.reportValidity())return;const d=new FormData(form);form.elements.prepared.value=`MediaWerstak · обращение\nРаздел: ${d.get('module')}\nТема: ${d.get('subject')}\nДата: ${new Date().toISOString()}\n\nПроблема и ожидаемый результат:\n${d.get('issue')}\n\nШаги:\n${d.get('steps')||'Не указаны'}\n\nОтправлено пользователем вручную.`;prepared.hidden=false;status.textContent='Текст готов. Скопируйте и отправьте его через контакт поддержки.';});
 form.querySelector('[data-sp-copy]').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(form.elements.prepared.value);status.textContent='Обращение скопировано. Отправьте его оператору.';}catch{form.elements.prepared.select();status.textContent='Выделен текст обращения. Скопируйте его вручную.';}});
})();
