(() => {
  const $ = s => document.querySelector(s);
  const atlas = $('.atlas');
  if (!atlas) return;
  // Geographic anchors, not political boundaries. Longitudes precede latitudes.
  const sites = {
    '-3000':[45.6,31.3,'两河流域 · Mesopotamia'],
    '-2500':[31.13,29.98,'吉萨 · Giza'],
    '-1750':[44.42,32.54,'巴比伦 · Babylon'],
    '-753':[12.5,41.9,'罗马 · Rome'],
    '-196':[31.3,29.9,'埃及 · Egypt'],
    '-27':[12.5,41.9,'罗马 · Rome'],
    200:[-98.84,19.69,'特奥蒂瓦坎 · Teotihuacan'],
    900:[103.86,13.44,'吴哥 · Angkor'],
    1200:[103.86,13.44,'吴哥 · Angkor'],
    1455:[8.27,50,'美因茨 · Mainz'],
    1550:[-3,16.77,'廷巴克图 · Timbuktu'],
    1805:[-6.2,36.1,'特拉法尔加角外 · Trafalgar'],
    1851:[-.17,51.5,'伦敦 · London'],
    1869:[32.34,30.6,'苏伊士运河 · Suez Canal'],
    1876:[-77,38.9,'美国专利局 · Washington, DC'],
    1889:[2.29,48.86,'巴黎 · Paris'],
    1903:[-75.67,36.02,'基蒂霍克附近 · Kill Devil Hills'],
    1945:[-122.42,37.77,'宪章签署地 · San Francisco'],
    1969:[-80.6,28.6,'发射地 · Kennedy Space Center'],
    1989:[6.05,46.23,'欧洲核子研究中心 · CERN'],
    2026:[-73.97,40.75,'联合国总部 · UN Headquarters']
  };
  const rows = [...document.querySelectorAll('.epochs li')].filter(r=>sites[r.dataset.year]);
  const pins = [...atlas.querySelectorAll('.pin')];
  const when = $('#when'), time = $('#time'), label = $('#place');
  let index = 0;
  const cards = pins.map((pin,i)=>{
    const card = document.createElement('button');
    $('#places').append(card);
    pin.onclick = card.onclick = () => focusSite(i);
    return card;
  });
  function focusSite(n) {
    pins.forEach((pin,i)=>{
      pin.setAttribute('aria-pressed', i===n);
      cards[i].setAttribute('aria-pressed', i===n);
    });
    const pin = pins[n];
    label.textContent = pin.title;
    const x = parseFloat(pin.style.left);
    label.style.left = Math.max(27,Math.min(73,x))+'%';
    label.style.top = pin.style.top;
    label.classList.toggle('lower',parseFloat(pin.style.top)<28);
  }
  function show(i) {
    index = i;
    const row = rows[i], y = +row.dataset.year;
    when.selectedIndex = i;
    time.value = i;
    time.setAttribute('aria-valuetext',when.options[i].text);
    $('#prev').disabled = i===0;
    $('#next').disabled = i===rows.length-1;
    $('#evidence').href = row.querySelector('a').href;
    const east = y<=-2500?[120,30.4,'良渚 · Liangzhu']:y<900?[112.5,34.6,'中原 · Central Plains']:
      y===900?[108.94,34.26,'长安 · Chang’an']:y===1200?[120.16,30.25,'临安 · Lin’an']:
      y===1945?[106.55,29.56,'重庆 · Chongqing']:[116.4,39.9,'北京 · Beijing'];
    const west = y<=-2500?[-1.83,51.18,'巨石阵 · Stonehenge']:[-2,53,'不列颠 · Britain'];
    [sites[y],east,west].forEach(([lon,lat,name],n)=>{
      const pin=pins[n], card=cards[n];
      pin.style.left=(50+lon*Math.cos(lat*Math.PI/270)/3.6)+'%';
      pin.style.top=(50-lat/1.8)+'%';
      pin.title=name;
      pin.setAttribute('aria-label',name);
      const cell=row.children[n+1];
      const title=cell.querySelector('small').cloneNode(true);
      const body=document.createElement('span');
      body.textContent=n===0?cell.querySelector('a').textContent.replace(' ↗',''):cell.lastChild.textContent;
      card.replaceChildren(title,body);
    });
    const world = pins[0].getBoundingClientRect(), britain = pins[2];
    britain.classList.remove('near');
    const box = britain.getBoundingClientRect();
    britain.classList.toggle('near',Math.hypot(world.x-box.x,world.y-box.y)<32);
    focusSite(0);
    [...$('#ticks').children].forEach((b,j)=>b.setAttribute('aria-pressed',i===j));
    const ticks = $('#ticks'), active = ticks.children[i];
    ticks.scrollLeft += active.getBoundingClientRect().left - ticks.getBoundingClientRect().left - (ticks.clientWidth-active.offsetWidth)/2;
    history.replaceState(null,'','#year='+y);
  }
  time.max=rows.length-1;
  rows.forEach((row,i)=>{
    const text=row.firstElementChild.textContent;
    when.add(new Option(text,String(i)));
    const b=document.createElement('button');
    b.textContent=row.dataset.year.replace('-','−');
    b.title=text;
    b.onclick=()=>show(i);
    $('#ticks').append(b);
  });
  when.onchange=()=>show(when.selectedIndex);
  time.oninput=()=>show(+time.value);
  $('#prev').onclick=()=>show(index-1);
  $('#next').onclick=()=>show(index+1);
  atlas.hidden=false;
  show(Math.max(0,rows.findIndex(r=>location.hash==='#year='+r.dataset.year)));
})();
