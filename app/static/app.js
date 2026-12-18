const STORAGE_KEY = 'alloy-session';
const STAGE_LABELS = { 1: '需求与检索', 2: '成分设计', 3: '组织与相', 4: '性能评估', 5: '制备工艺', 6: '多目标决策' };
const STATUS_LABELS = { ready: '已就绪', planned: '待实现' };

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

const state = {
  sid: null,
  busy: false,
  skills: [],
  skillDetails: new Map(),
  skillFilter: 'all',
  search: '',
  activeSkillId: null,
};

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

async function api(path, request = undefined) {
  let method = 'GET';
  let body;
  if (request !== undefined) {
    if ('method' in request || 'body' in request) {
      method = request.method || 'GET';
      body = request.body;
    } else {
      method = 'POST';
      body = request;
    }
  }
  const options = { method };
  if (body !== undefined) {
    options.headers = { 'Content-Type': 'application/json' };
    options.body = JSON.stringify(body);
  }
  const res = await fetch(path, options);
  let data = null;
  try { data = await res.json(); } catch { /* 非 JSON 响应 */ }
  if (!res.ok) {
    const detail = data?.detail;
    throw Error(typeof detail === 'string' ? detail : JSON.stringify(detail || `请求失败（${res.status}）`));
  }
  return data;
}

const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));

function scrollToBottom() {
  const box = $('#messages');
  box.scrollTop = box.scrollHeight;
}

let toastTimer = null;
function toast(message) {
  const node = $('#toast');
  node.textContent = message;
  node.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => node.classList.remove('show'), 2400);
}

function lock(value) {
  state.busy = value;
  ['#send', '#prompt', '#new-chat'].forEach(sel => { $(sel).disabled = value; });
  $$('.confirm-btn').forEach(btn => { btn.disabled = value; });
}

function skillName(id) {
  return state.skills.find(skill => skill.id === id)?.name || id;
}

function skillById(id) {
  return state.skills.find(skill => skill.id === id);
}

/* ---------- Skill 目录与详情 ---------- */

function statusBadge(status) {
  const badge = el('span', `badge ${status === 'ready' ? 'ok' : 'pending'}`, STATUS_LABELS[status] || status);
  return badge;
}

async function loadSkills() {
  state.skills = await api('/api/skills');
  renderSkills();
}

function renderSkills() {
  const list = $('#skill-list');
  list.replaceChildren();
  const keyword = state.search.trim().toLowerCase();
  const filtered = state.skills.filter(skill => {
    if (state.skillFilter !== 'all' && skill.status !== state.skillFilter) return false;
    if (!keyword) return true;
    return [skill.name, skill.description, skill.id].some(text => (text || '').toLowerCase().includes(keyword));
  });
  $('#skill-count').textContent = String(state.skills.length);
  if (!filtered.length) {
    list.append(el('p', 'muted empty', '没有匹配的 Skill'));
    return;
  }
  for (const skill of filtered) {
    const card = el('button', 'skill-card');
    card.type = 'button';
    const head = el('div', 'skill-head');
    head.append(el('strong', 'skill-name', skill.name), statusBadge(skill.status));
    const desc = el('p', 'skill-desc', skill.description);
    const meta = el('div', 'skill-meta');
    meta.append(
      el('span', 'tag', `阶段 · ${STAGE_LABELS[skill.stage] || skill.stage}`),
      el('span', 'tag', skill.transport === 'mcp' ? 'MCP' : 'Python'),
      el('span', 'tag', `v${skill.version || '-'}`),
    );
    card.append(head, desc, meta);
    card.addEventListener('click', () => openSkillDetail(skill.id));
    list.append(card);
  }
}

async function openSkillDetail(id) {
  const basic = skillById(id);
  if (!basic) return;
  state.activeSkillId = id;
  $('#skill-title').textContent = basic.name;
  $('#skill-id').textContent = basic.id;
  $('#skill-desc').textContent = basic.description;
  renderSkillMeta(basic);
  $('#skill-instructions').textContent = '加载中…';
  $('#skill-input-schema').textContent = '';
  $('#skill-output-schema').textContent = '';
  $('#skill-dialog').showModal();
  try {
    let detail = state.skillDetails.get(id);
    if (!detail) {
      detail = await api(`/api/skills/${encodeURIComponent(id)}`);
      state.skillDetails.set(id, detail);
    }
    $('#skill-instructions').textContent = detail.instructions || '（无指令说明）';
    $('#skill-input-schema').textContent = JSON.stringify(detail.input_schema, null, 2);
    $('#skill-output-schema').textContent = JSON.stringify(detail.output_schema, null, 2);
    renderSkillMeta({ ...basic, ...detail });
  } catch (err) {
    $('#skill-instructions').textContent = `加载失败：${err.message}`;
  }
}

function renderSkillMeta(skill) {
  const meta = $('#skill-meta');
  meta.replaceChildren();
  const entries = [
    ['状态', STATUS_LABELS[skill.status] || skill.status],
    ['阶段', STAGE_LABELS[skill.stage] || String(skill.stage ?? '-')],
    ['传输方式', skill.transport || '-'],
    ['版本', skill.version || '-'],
  ];
  for (const [label, value] of entries) {
    const wrap = el('div', 'meta-item');
    wrap.append(el('dt', null, label), el('dd', null, value));
    meta.append(wrap);
  }
}

/* ---------- 会话管理 ---------- */

function formatTime(value) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return '';
  return date.toLocaleString('zh-CN', { month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' });
}

async function loadSessions() {
  const sessions = await api('/api/sessions');
  const box = $('#session-list');
  box.replaceChildren();
  if (!sessions.length) {
    box.append(el('p', 'muted empty', '暂无会话'));
    return;
  }
  for (const session of sessions) {
    const item = el('button', `session-item${session.id === state.sid ? ' active' : ''}`);
    item.type = 'button';
    item.dataset.sid = session.id;
    item.append(
      el('span', 'session-title', session.title || '未命名会话'),
      el('span', 'session-time', formatTime(session.created)),
    );
    item.addEventListener('click', () => selectSession(session.id));
    box.append(item);
  }
}

async function selectSession(id) {
  if (state.busy) {
    toast('任务执行中，请等待完成');
    return;
  }
  state.sid = id;
  localStorage.setItem(STORAGE_KEY, id);
  $$('#session-list .session-item').forEach(item => item.classList.toggle('active', item.dataset.sid === id));
  try {
    await restoreSession(id);
    await loadSessions();
  } catch (err) {
    state.sid = null;
    localStorage.removeItem(STORAGE_KEY);
    renderWelcome();
    toast(err.message);
  }
}

async function ensureSession(title) {
  if (state.sid) return state.sid;
  const session = await api('/api/sessions', {
    method: 'POST',
    body: { title: (title || '材料设计对话').slice(0, 40) },
  });
  state.sid = session.id;
  localStorage.setItem(STORAGE_KEY, state.sid);
  await loadSessions();
  return state.sid;
}

function newChat() {
  if (state.busy) {
    toast('任务执行中，请等待完成');
    return;
  }
  state.sid = null;
  localStorage.removeItem(STORAGE_KEY);
  $$('#session-list .session-item').forEach(item => item.classList.remove('active'));
  renderWelcome();
  $('#prompt').focus();
}

async function restoreSession(id) {
  const data = await api(`/api/sessions/${encodeURIComponent(id)}`);
  const messages = $('#messages');
  messages.replaceChildren();
  if (!data.messages?.length) {
    renderWelcome();
  } else {
    for (const message of data.messages) {
      appendMessage(message.role === 'user' ? 'user' : 'assistant', message.content, { scroll: false });
    }
  }
  for (const plan of data.plans || []) renderPlan(plan, false);
  for (const run of (data.runs || []).filter(item => item.status === 'running')) {
    const card = createRunCard(run.id);
    pollRun(run.id, card).catch(err => appendMessage('error', err.message));
  }
  scrollToBottom();
}

/* ---------- 对话与工作流 ---------- */

function renderWelcome() {
  const wrap = el('div', 'welcome');
  wrap.append(
    el('h1', null, '从一个材料设计任务开始'),
    el('p', null, '用自然语言描述目标。智能体会检索已注册 Skill，生成候选工作流，并在你确认后逐步调用执行。'),
  );
  const tips = el('ul', 'welcome-tips');
  ['在右侧查看每个已注册 Skill 的说明、输入输出 Schema',
    '点击方案步骤中的 Skill 可查看详情',
    '在「模型设置」中配置 OpenAI 兼容接口后即可开始语义规划'].forEach(text => {
    tips.append(el('li', null, text));
  });
  wrap.append(tips);
  $('#messages').replaceChildren(wrap);
}

function appendMessage(role, text, { scroll = true } = {}) {
  const box = $('#messages');
  box.querySelector('.welcome')?.remove();
  const article = el('article', `message ${role}`);
  article.textContent = text;
  box.append(article);
  if (scroll) scrollToBottom();
  return article;
}

function renderPlan(plan, includeReply) {
  if (includeReply && plan.reply) appendMessage('assistant', plan.reply);
  if (!plan.candidates?.length) return;
  const box = $('#messages');
  box.querySelector('.welcome')?.remove();

  const card = el('article', 'plan-card');
  const head = el('div', 'plan-head');
  head.append(
    el('strong', null, '候选工作流'),
    el('span', 'muted', plan.planner || '智能体规划'),
  );
  card.append(head, el('p', 'plan-summary',
    `已检索 ${plan.catalog?.length ?? state.skills.length} 个智能体介绍，请选择候选方案；确认后将逐步调用对应 Skill。`));

  for (const candidate of plan.candidates) {
    const item = el('div', 'candidate');
    const top = el('div', 'candidate-head');
    top.append(el('strong', null, candidate.name), el('span', 'tag', `${candidate.rounds} 轮`));
    item.append(top, el('p', 'candidate-reason', candidate.reason));

    const steps = el('div', 'step-chips');
    candidate.steps.forEach((skillId, index) => {
      if (index > 0) steps.append(el('span', 'step-arrow', '→'));
      const skill = skillById(skillId);
      const chip = el('button', `skill-chip ${skill?.status === 'ready' ? 'ready' : 'planned'}`);
      chip.type = 'button';
      chip.title = skillId;
      chip.textContent = skill ? skill.name : skillId;
      chip.addEventListener('click', () => openSkillDetail(skillId));
      steps.append(chip);
    });
    item.append(steps);

    const confirm = el('button', 'primary confirm-btn', '确认并执行');
    confirm.type = 'button';
    confirm.addEventListener('click', () => execute(plan, candidate, item, card));
    item.append(confirm);
    card.append(item);
  }
  box.append(card);
  scrollToBottom();
}

async function execute(plan, candidate, candidateEl, card) {
  if (state.busy) return;
  lock(true);
  try {
    const run = await api(`/api/plans/${encodeURIComponent(plan.id)}/confirm`, {
      method: 'POST',
      body: { candidate_id: candidate.id },
    });
    $$('.confirm-btn', card).forEach(btn => btn.remove());
    card.querySelectorAll('.candidate').forEach(node => node.classList.remove('selected'));
    candidateEl.classList.add('selected');
    const runCard = createRunCard(run.id);
    await pollRun(run.id, runCard);
  } catch (err) {
    appendMessage('error', err.message);
  } finally {
    lock(false);
  }
}

function createRunCard(runId) {
  const card = el('article', 'run-card running');
  const head = el('div', 'run-head');
  const status = el('span', 'run-state', '工作流执行中…');
  head.append(el('strong', null, '执行进度'), status, el('span', 'muted run-id', `#${runId.slice(0, 8)}`));
  const timeline = el('div', 'run-timeline');
  card.append(head, timeline);
  $('#messages').append(card);
  scrollToBottom();
  return card;
}

function stageStatus(result) {
  const status = result?.status;
  if (status === 'ok') return ['done', '已完成'];
  if (status === 'needs_input') return ['warn', '需补充输入'];
  if (status === 'not_implemented') return ['pending', '待实现'];
  return ['done', '已完成'];
}

function renderStageRow(row, event) {
  const completed = event.status === 'completed';
  row.classList.toggle('completed', completed);
  row.querySelector('.stage-status').className = 'stage-status running';
  let label = '执行中';
  if (completed) {
    const [cls, text] = stageStatus(event.result);
    row.querySelector('.stage-status').className = `stage-status ${cls}`;
    label = text;
  }
  row.querySelector('.stage-status').textContent = label;
  if (completed) {
    if (event.note) {
      const note = el('p', 'stage-note', event.note);
      row.append(note);
    }
    const raw = el('details', 'raw-result');
    raw.append(el('summary', null, '查看 Skill 返回结果'));
    const pre = el('pre', 'code-block');
    pre.textContent = JSON.stringify(event.result, null, 2);
    raw.append(pre);
    row.append(raw);
  }
}

function handleRunEvent(timeline, event) {
  if (event.type !== 'stage') return;
  const key = `${event.round}:${event.skill_id}`;
  let row = timeline.querySelector(`[data-key="${CSS.escape(key)}"]`);
  if (!row) {
    row = el('div', 'stage-call running');
    row.dataset.key = key;
    const dot = el('span', 'stage-dot');
    const main = el('div', 'stage-main');
    const line = el('div', 'stage-line');
    const title = el('button', 'stage-title', event.title || skillName(event.skill_id));
    title.type = 'button';
    title.addEventListener('click', () => openSkillDetail(event.skill_id));
    line.append(title, el('span', 'stage-round', `第 ${event.round} 轮`), el('span', 'stage-status running', '执行中'));
    main.append(line);
    row.append(dot, main);
    timeline.append(row);
  }
  renderStageRow(row, event);
  scrollToBottom();
}

async function pollRun(runId, card) {
  let seen = 0;
  const timeline = $('.run-timeline', card);
  while (true) {
    const run = await api(`/api/runs/${encodeURIComponent(runId)}`);
    for (const event of (run.events || []).slice(seen)) handleRunEvent(timeline, event);
    seen = (run.events || []).length;
    if (run.status !== 'running') {
      card.classList.remove('running');
      card.classList.add(run.status);
      const stateText = $('.run-state', card);
      stateText.textContent = run.status === 'completed' ? '执行完成' : '执行失败';
      if (run.error) appendMessage('error', run.error);
      else if (run.result?.conclusion) appendMessage('assistant', run.result.conclusion);
      return run;
    }
    await sleep(600);
  }
}

/* ---------- 配置与模型设置 ---------- */

async function loadConfig() {
  try {
    const config = await api('/api/config');
    const badge = $('#mode-badge');
    if (config.mode === 'openai') badge.textContent = `模型规划 · ${config.model}`;
    else if (config.mode === 'google') badge.textContent = `Google · ${config.model}`;
    else badge.textContent = '本地演示模式';
    badge.classList.toggle('ready', config.mode !== 'demo');
  } catch {
    $('#mode-badge').textContent = '状态未知';
  }
}

async function openModelSettings() {
  const dialog = $('#model-dialog');
  $('#model-feedback').textContent = '读取配置…';
  $('#model-key').value = '';
  if (!dialog.open) dialog.showModal();
  try {
    const settings = await api('/api/model-settings');
    $('#model-url').value = settings.base_url || '';
    $('#model-name').value = settings.model_name || '';
    $('#model-key').placeholder = settings.has_api_key ? '已保存密钥，留空保留' : '输入 API Key';
    $('#model-feedback').textContent = `当前模式：${settings.mode}`;
  } catch (err) {
    $('#model-feedback').textContent = err.message;
  }
}

async function modelAction(test) {
  const form = $('#model-form');
  if (!form.reportValidity()) return;
  const controls = $$('button, input', form);
  controls.forEach(control => { control.disabled = true; });
  $('#model-feedback').textContent = test ? '正在测试模型连接…' : '正在保存配置…';
  try {
    const result = await api(`/api/model-settings${test ? '/test' : ''}`, {
      method: 'POST',
      body: {
        base_url: $('#model-url').value,
        api_key: $('#model-key').value,
        model_name: $('#model-name').value,
      },
    });
    $('#model-feedback').textContent = result.message || (test ? '模型连通性测试成功' : '配置已保存');
    if (!test) {
      $('#model-key').value = '';
      $('#model-key').placeholder = '已保存密钥，留空保留';
      await loadConfig();
      toast('模型配置已保存并生效');
    }
  } catch (err) {
    $('#model-feedback').textContent = err.message;
  } finally {
    controls.forEach(control => { control.disabled = false; });
  }
}

/* ---------- 事件绑定与初始化 ---------- */

function bindEvents() {
  $('#composer').addEventListener('submit', async event => {
    event.preventDefault();
    if (state.busy) return;
    const prompt = $('#prompt');
    const message = prompt.value.trim();
    if (!message) return;
    lock(true);
    appendMessage('user', message);
    prompt.value = '';
    try {
      const sid = await ensureSession(message);
      const plan = await api('/api/plans', { method: 'POST', body: { session_id: sid, message } });
      renderPlan(plan, true);
    } catch (err) {
      appendMessage('error', err.message);
    } finally {
      lock(false);
      prompt.focus();
    }
  });

  $('#prompt').addEventListener('keydown', event => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      $('#composer').requestSubmit();
    }
  });

  $$('.chip-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      $('#prompt').value = btn.dataset.prompt || '';
      $('#prompt').focus();
    });
  });

  $('#new-chat').addEventListener('click', newChat);
  $('#toggle-skills').addEventListener('click', () => {
    const panel = $('#skills-panel');
    const hidden = panel.classList.toggle('collapsed');
    $('#toggle-skills').setAttribute('aria-expanded', String(!hidden));
  });

  $('#model-settings').addEventListener('click', openModelSettings);
  $('#model-close').addEventListener('click', () => $('#model-dialog').close());
  $('#model-dialog').addEventListener('close', () => {
    // 关闭弹窗时恢复可能被禁用的表单控件
    $$('#model-form button, #model-form input').forEach(control => { control.disabled = false; });
  });
  $('#model-test').addEventListener('click', () => modelAction(true));
  $('#model-form').addEventListener('submit', event => {
    event.preventDefault();
    modelAction(false);
  });

  $('#skill-close').addEventListener('click', () => $('#skill-dialog').close());
  $('#skill-dialog').addEventListener('click', event => {
    if (event.target === $('#skill-dialog')) $('#skill-dialog').close();
  });
  $('#skill-use').addEventListener('click', () => {
    const skill = skillById(state.activeSkillId);
    $('#skill-dialog').close();
    if (!skill) return;
    const prompt = $('#prompt');
    const prefix = `请使用「${skill.name}」Skill（${skill.id}）：`;
    prompt.value = prompt.value.trim() ? `${prefix}${prompt.value.trim()}` : prefix;
    prompt.focus();
  });

  $('#skill-search').addEventListener('input', event => {
    state.search = event.target.value;
    renderSkills();
  });
  $$('.filter-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      $$('.filter-tab').forEach(item => item.classList.remove('active'));
      tab.classList.add('active');
      state.skillFilter = tab.dataset.filter;
      renderSkills();
    });
  });
}

async function init() {
  bindEvents();
  renderWelcome();
  try {
    await loadSkills();
  } catch (err) {
    toast(`加载 Skill 失败：${err.message}`);
  }
  await Promise.allSettled([loadConfig(), loadSessions()]);
  const saved = localStorage.getItem(STORAGE_KEY);
  if (saved) {
    state.sid = saved;
    try {
      await restoreSession(saved);
      await loadSessions();
    } catch {
      state.sid = null;
      localStorage.removeItem(STORAGE_KEY);
      renderWelcome();
    }
  }
}

init();

const graphColors={Literature:'#7c3aed',Knowledge:'#24684f',Material:'#2563eb',Property:'#e67e22',Value:'#dc2626',Process:'#0f9d8a',Node:'#64748b'};
let graphState=null,graphFrame=0;
function graphColor(kind){return graphColors[kind]||graphColors.Node}
function graphRadius(node){return node.kind==='Literature'?11:node.kind==='Knowledge'?5:7}
function graphResize(){
    const canvas=$('#graph-canvas'),stage=$('#graph-stage'),rect=stage.getBoundingClientRect(),dpr=Math.min(devicePixelRatio||1,2);
    canvas.width=Math.max(1,Math.round(rect.width*dpr));canvas.height=Math.max(1,Math.round(rect.height*dpr));
    if(graphState){graphState.width=rect.width;graphState.height=rect.height;graphState.dpr=dpr;drawGraph()}
    return {width:rect.width,height:rect.height,dpr};
}
function graphWorldPoint(event){
    const rect=$('#graph-canvas').getBoundingClientRect(),s=graphState;
    return {screenX:event.clientX-rect.left,screenY:event.clientY-rect.top,x:(event.clientX-rect.left-s.offsetX)/s.scale,y:(event.clientY-rect.top-s.offsetY)/s.scale};
}
function graphNodeAt(point){
    if(!graphState)return null;
    for(let i=graphState.nodes.length-1;i>=0;i--){const n=graphState.nodes[i],r=graphRadius(n)+5/graphState.scale;if(Math.hypot(n.x-point.x,n.y-point.y)<=r)return n}
    return null;
}
function distanceToSegment(p,a,b){
    const dx=b.x-a.x,dy=b.y-a.y,l2=dx*dx+dy*dy;if(!l2)return Math.hypot(p.x-a.x,p.y-a.y);
    const t=Math.max(0,Math.min(1,((p.x-a.x)*dx+(p.y-a.y)*dy)/l2));return Math.hypot(p.x-(a.x+t*dx),p.y-(a.y+t*dy));
}
function graphLinkAt(point){
    if(!graphState)return null;const threshold=6/graphState.scale;
    for(const link of graphState.links)if(distanceToSegment(point,link.sourceNode,link.targetNode)<=threshold)return link;
    return null;
}
function showGraphTooltip(item,point){
    const tip=$('#graph-tooltip');
    if(!item){tip.hidden=true;return}
    if(item.sourceNode)tip.textContent=`${item.sourceNode.label}\n— ${item.type} →\n${item.targetNode.label}`;
    else tip.textContent=`${item.kind}\n${item.label}${item.paper_id?`\n文献：${item.paper_id}`:''}`;
    const stage=$('#graph-stage'),maxX=Math.max(8,stage.clientWidth-350),maxY=Math.max(8,stage.clientHeight-110);
    tip.style.left=Math.min(maxX,point.screenX+14)+'px';tip.style.top=Math.min(maxY,point.screenY+14)+'px';tip.hidden=false;
}
function drawGraph(){
    if(!graphState)return;const canvas=$('#graph-canvas'),ctx=canvas.getContext('2d'),s=graphState;
    ctx.setTransform(s.dpr,0,0,s.dpr,0,0);ctx.clearRect(0,0,s.width,s.height);
    ctx.save();ctx.translate(s.offsetX,s.offsetY);ctx.scale(s.scale,s.scale);
    ctx.lineWidth=1/s.scale;ctx.strokeStyle='#9bada4aa';
    for(const link of s.links){ctx.beginPath();ctx.moveTo(link.sourceNode.x,link.sourceNode.y);ctx.lineTo(link.targetNode.x,link.targetNode.y);ctx.stroke()}
    for(const node of s.nodes){
        const selected=node===s.hoverNode||node===s.dragNode,r=graphRadius(node)+(selected?2:0);
        ctx.beginPath();ctx.arc(node.x,node.y,r,0,Math.PI*2);ctx.fillStyle=graphColor(node.kind);ctx.fill();
        if(selected){ctx.lineWidth=2/s.scale;ctx.strokeStyle='#102c24';ctx.stroke()}
        const labelVisible=selected||node.kind==='Literature'||(s.scale>.82&&['Material','Property','Process'].includes(node.kind));
        if(labelVisible){const label=node.label.length>24?node.label.slice(0,23)+'…':node.label;ctx.font=`${Math.max(9,11/s.scale)}px sans-serif`;ctx.fillStyle='#263b33';ctx.fillText(label,node.x+r+4/s.scale,node.y+4/s.scale)}
    }
    if(s.hoverLink&&!s.hoverNode){const l=s.hoverLink;ctx.lineWidth=3/s.scale;ctx.strokeStyle='#153d31';ctx.beginPath();ctx.moveTo(l.sourceNode.x,l.sourceNode.y);ctx.lineTo(l.targetNode.x,l.targetNode.y);ctx.stroke()}
    ctx.restore();
}
function graphPhysics(){
    const s=graphState;if(!s||s.steps<=0){graphFrame=0;drawGraph();return}
    for(let pass=0;pass<2;pass++){
        const nodes=s.nodes;
        for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){
            const a=nodes[i],b=nodes[j],dx=b.x-a.x,dy=b.y-a.y,d2=Math.max(100,dx*dx+dy*dy),d=Math.sqrt(d2),force=850/d2,nx=dx/d,ny=dy/d;
            a.vx-=nx*force;a.vy-=ny*force;b.vx+=nx*force;b.vy+=ny*force;
        }
        for(const link of s.links){const a=link.sourceNode,b=link.targetNode,dx=b.x-a.x,dy=b.y-a.y,d=Math.max(1,Math.hypot(dx,dy)),force=(d-72)*.008,nx=dx/d,ny=dy/d;a.vx+=nx*force;a.vy+=ny*force;b.vx-=nx*force;b.vy-=ny*force}
        for(const n of nodes){
            if(n===s.dragNode){n.vx=n.vy=0;continue}
            n.vx+=(s.width/2-n.x)*.0008;n.vy+=(s.height/2-n.y)*.0008;n.vx*=.82;n.vy*=.82;n.x=Math.max(20,Math.min(s.width-20,n.x+n.vx));n.y=Math.max(20,Math.min(s.height-20,n.y+n.vy));
        }
    }
    s.steps-=2;drawGraph();graphFrame=requestAnimationFrame(graphPhysics);
}
function renderKnowledgeGraph(data){
    cancelAnimationFrame(graphFrame);const size=graphResize(),nodes=data.nodes.map((node,index)=>({...node,x:size.width/2+Math.cos(index*2.399)*Math.min(size.width,size.height)*(.12+.35*(index/Math.max(1,data.nodes.length))),y:size.height/2+Math.sin(index*2.399)*Math.min(size.width,size.height)*(.12+.35*(index/Math.max(1,data.nodes.length))),vx:0,vy:0})),byId=new Map(nodes.map(node=>[node.id,node]));
    const links=data.links.map(link=>({...link,sourceNode:byId.get(link.source),targetNode:byId.get(link.target)})).filter(link=>link.sourceNode&&link.targetNode);
    graphState={nodes,links,width:size.width,height:size.height,dpr:size.dpr,scale:1,offsetX:0,offsetY:0,steps:220,hoverNode:null,hoverLink:null,dragNode:null,panning:false,lastX:0,lastY:0};
    const legend=$('#graph-legend');legend.replaceChildren();for(const [kind,count] of Object.entries(data.stats||{})){const item=document.createElement('span'),dot=document.createElement('i');dot.style.background=graphColor(kind);item.append(dot,document.createTextNode(`${kind} ${count}`));legend.append(item)}
    $('#graph-empty').hidden=nodes.length>0;$('#graph-status').textContent=`显示 ${nodes.length} 个节点、${links.length} 条关系${data.truncated?`（共 ${data.total_relationships} 条，已限制显示）`:''}`;
    graphFrame=requestAnimationFrame(graphPhysics);
}
async function loadKnowledgeGraph(){
    $('#graph-status').textContent='正在读取 Neo4j 图谱…';$('#graph-empty').hidden=true;$('#graph-refresh').disabled=true;
    try{renderKnowledgeGraph(await api('/api/knowledge-graph?limit=1000'))}catch(e){graphState=null;$('#graph-status').textContent=e.message;$('#graph-empty').textContent='图谱加载失败，请确认 Neo4j 已启动。';$('#graph-empty').hidden=false}finally{$('#graph-refresh').disabled=false}
}
$('#knowledge-graph').onclick=()=>{$('#graph-dialog').showModal();requestAnimationFrame(loadKnowledgeGraph)};
$('#graph-refresh').onclick=loadKnowledgeGraph;
$('#graph-close').onclick=()=>$('#graph-dialog').close();
$('#graph-dialog').addEventListener('close',()=>{cancelAnimationFrame(graphFrame);graphFrame=0;$('#graph-tooltip').hidden=true});
$('#graph-canvas').addEventListener('pointerdown',event=>{if(!graphState)return;const point=graphWorldPoint(event),node=graphNodeAt(point);event.currentTarget.setPointerCapture(event.pointerId);graphState.dragNode=node;graphState.panning=!node;graphState.lastX=point.screenX;graphState.lastY=point.screenY;event.currentTarget.classList.add('dragging')});
$('#graph-canvas').addEventListener('pointermove',event=>{
    if(!graphState)return;const point=graphWorldPoint(event),s=graphState;
    if(s.dragNode){s.dragNode.x=point.x;s.dragNode.y=point.y;s.dragNode.vx=s.dragNode.vy=0;s.steps=Math.max(s.steps,30)}
    else if(s.panning){s.offsetX+=point.screenX-s.lastX;s.offsetY+=point.screenY-s.lastY;s.lastX=point.screenX;s.lastY=point.screenY}
    else{s.hoverNode=graphNodeAt(point);s.hoverLink=s.hoverNode?null:graphLinkAt(point);showGraphTooltip(s.hoverNode||s.hoverLink,point)}drawGraph();
});
function finishGraphPointer(event){if(!graphState)return;graphState.dragNode=null;graphState.panning=false;event.currentTarget.classList.remove('dragging')}
$('#graph-canvas').addEventListener('pointerup',finishGraphPointer);$('#graph-canvas').addEventListener('pointercancel',finishGraphPointer);$('#graph-canvas').addEventListener('pointerleave',event=>{if(graphState&&!graphState.panning&&!graphState.dragNode){graphState.hoverNode=graphState.hoverLink=null;showGraphTooltip(null,event);drawGraph()}});
$('#graph-canvas').addEventListener('wheel',event=>{if(!graphState)return;event.preventDefault();const point=graphWorldPoint(event),old=graphState.scale,next=Math.max(.35,Math.min(3,old*Math.exp(-event.deltaY*.001)));graphState.offsetX=point.screenX-point.x*next;graphState.offsetY=point.screenY-point.y*next;graphState.scale=next;drawGraph()},{passive:false});
window.addEventListener('resize',()=>{if(graphState&&$('#graph-dialog').open)graphResize()});
