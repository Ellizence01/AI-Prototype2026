  const $  = (s, r=document) => r.querySelector(s);
  const $$ = (s, r=document) => [...r.querySelectorAll(s)];
  const toast = (msg) => { const t=$('#toast'); t.textContent=msg; t.classList.add('show'); setTimeout(()=>t.classList.remove('show'),1800); };

  // จำค่าภาษา/ธีมไว้ (ใช้ try/catch เผื่อ browser บล็อก storage)
  const load = (k, d) => { try { return localStorage.getItem(k) || d } catch(e){ return d } };
  const save = (k, v) => { try { localStorage.setItem(k, v) } catch(e){} };

  // 1) สลับภาษา TH/EN
  function setLang(l){ document.body.classList.remove('lang-th','lang-en'); document.body.classList.add('lang-'+l); document.documentElement.lang=l; save('cvLang', l); }
  $('#langBtn').onclick = () => setLang(document.body.classList.contains('lang-th') ? 'en' : 'th');
  setLang(load('cvLang','th'));

  // 2) Dark mode
  function setTheme(d){ document.body.classList.toggle('dark', d); $('#themeBtn').textContent = d ? '☀️' : '🌙'; save('cvDark', d ? '1' : '0'); }
  $('#themeBtn').onclick = () => setTheme(!document.body.classList.contains('dark'));
  setTheme(load('cvDark','0') === '1');

  // 3) About: ดูเพิ่มเติม / ย่อ
  $('#aboutBtn').onclick = () => {
    const box = $('#aboutText'); const open = box.classList.toggle('clamp') === false;
    $('#aboutBtn').innerHTML = open
      ? '<span class="th">ย่อ</span><span class="en">see less</span>'
      : '<span class="th">…ดูเพิ่มเติม</span><span class="en">…see more</span>';
  };

  // 4) Skills: กรองตามหมวด + ค้นหา
  let activeCat = 'all';
  function filterSkills(){
    const q = $('#searchBox').value.trim().toLowerCase();
    $$('#skillList .skill').forEach(el => {
      const okCat = activeCat === 'all' || el.dataset.cat === activeCat;
      const okQ = !q || el.textContent.toLowerCase().includes(q);
      el.classList.toggle('hide', !(okCat && okQ));
    });
  }
  $$('#filters .chip').forEach(c => c.onclick = () => {
    $$('#filters .chip').forEach(x => x.classList.remove('active'));
    c.classList.add('active'); activeCat = c.dataset.cat; filterSkills();
  });
  $('#searchBox').addEventListener('input', filterSkills);

  // 5) ปุ่ม Connect / คัดลอกลิงก์
  let pending = false;
  $('#connectBtn').onclick = (e) => {
    pending = !pending;
    e.target.innerHTML = pending
      ? '<span class="th">รอการตอบรับ</span><span class="en">Pending</span>'
      : '<span class="th">เชื่อมต่อ</span><span class="en">Connect</span>';
    e.target.classList.toggle('fill', !pending);
  };
  $('#copyBtn').onclick = async () => {
    try { await navigator.clipboard.writeText(location.href); toast('Copied!'); }
    catch(e){ toast(location.href); }
  };
