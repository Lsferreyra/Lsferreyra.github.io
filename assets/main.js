(function(){
  function filters(root) {
    const buttons=[...root.querySelectorAll('[data-filter]')];
    const cards=[...root.querySelectorAll('[data-note]')];
    if(!buttons.length||!cards.length)return;
    const search=root.querySelector('input[type=search]');
    const empty=root.querySelector('.empty');
    let selected='todos';
    const normalize=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
    function apply(){
      let shown=0;
      const q=normalize(search?.value.trim()||'');
      cards.forEach(card=>{
        const visible=(selected==='todos'||card.dataset.note===selected)&&normalize(card.textContent).includes(q);
        card.hidden=!visible; if(visible)shown++;
      });
      if(empty)empty.hidden=shown>0;
    }
    buttons.forEach(button=>button.addEventListener('click',()=>{
      selected=button.dataset.filter;
      buttons.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
      apply();
    }));
    search?.addEventListener('input',apply);
  }
  document.querySelectorAll('[data-note-index]').forEach(filters);
  const pages=[...document.querySelectorAll('[data-page]')];
  if(pages.length){
    function route(){
      const target=location.hash.slice(1)||'inicio';
      const page=pages.find(p=>p.dataset.page===target)||pages.find(p=>p.dataset.page==='inicio');
      pages.forEach(p=>p.hidden=p!==page);
      const routeKey=page.dataset.group||page.dataset.page;
      document.querySelectorAll('.nav a').forEach(a=>{
        if(a.getAttribute('href')==='#'+routeKey)a.setAttribute('aria-current','page');
        else a.removeAttribute('aria-current');
      });
      document.title=(page.dataset.title||'Inicio')+' · Lucas Ferreyra';
      window.scrollTo(0,0);
    }
    window.addEventListener('hashchange',route);route();
  }
})();
