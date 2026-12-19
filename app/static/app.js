'use strict';

const STORAGE_KEY = 'alloy-session';
const DRAFT_PREFIX = 'alloy-draft:';
const PINNED_KEY = 'alloy-pinned-sessions';
const STAGE_LABELS = {1: '需求与检索', 2: '成分设计', 3: '组织与相', 4: '性能评估', 5: '制备工艺', 6: '多目标决策'};
const STATUS_LABELS = {ready: '已就绪', planned: '待实现'};
const DEFAULT_GOALS = {tensile: 320, yield_strength: 180, elongation: 12};
const MAX_PROMPT = 6000;

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => Array.from(root.querySelectorAll(selector));

function loadPinned() {
  try {
    const raw = JSON.parse(localStorage.getItem(PINNED_KEY) || '[]');
    return Array.isArray(raw) ? raw.filter(item => typeof item === 'string') : [];
  } catch {
    return [];
  }
}

function savePinned() {
  try {
    localStorage.setItem(PINNED_KEY, JSON.stringify(Array.from(state.pinned)));
  } catch {
    /* storage unavailable */
  }
}

function getStoredSid() {
  try {
    return localStorage.getItem(STORAGE_KEY) || null;
  } catch {
    return null;
  }
}

function storeSid(sid) {
  try {
    if (sid) localStorage.setItem(STORAGE_KEY, sid);
    else localStorage.removeItem(STORAGE_KEY);
  } catch {
    /* storage unavailable */
  }
}

const state = {
  sid: null,
  sessionDetail: null,
  timeline: [],
  hasTimeline: false,
  restoreSeq: 0,
  sessions: [],
  sessionSearch: '',
  pinned: new Set(loadPinned()),
  skills: [],
  skillDetails: new Map(),
  skillFilter: 'all',
  skillSearch: '',
  activeSkillId: null,
  skillTrigger: null,
  activities: new Map(),
  pollers: new Map(),
  composing: false,
  config: null,
  toastTimer: null,
  modelBusy: false
};

function el(tag, className = '', text = '') {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined && text !== null && text !== '') node.textContent = text;
  return node;
}

function escapeHtml(value) {
  return String(value ?? '').replace(/[&<>"']/g, ch => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[ch]));
}

function sanitizeUrl(url) {
  const value = String(url || '').trim();
  if (!value) return '';
  return /^(https?:\/\/|mailto:|\/|#)/i.test(value) ? value : '';
}

function abortError(message = '已取消') {
  const error = new Error(message);
  error.name = 'AbortError';
  return error;
}

function timeoutError(message = '请求超时，请稍后重试') {
  const error = new Error(message);
  error.name = 'TimeoutError';
  return error;
}

function normalizeApiError(status, detail) {
  if (Array.isArray(detail)) {
    const messages = detail.map(item => {
      if (!item || typeof item !== 'object') return String(item);
      const field = Array.isArray(item.loc) ? item.loc[item.loc.length - 1] : '';
      const text = item.msg || '参数不正确';
      return field ? `${field}: ${text}` : text;
    }).filter(Boolean);
    if (messages.length) return messages.join('；');
  }
  if (typeof detail === 'string' && detail.trim()) return detail.trim();
  if (detail && typeof detail === 'object' && typeof detail.message === 'string') return detail.message;
  return `请求失败（${status}）`;
}

async function api(path, request, options = {}) {
  let method = 'GET';
  let body;
  if (request !== undefined && request !== null) {
    if (typeof request === 'object' && typeof request.method === 'string') {
      method = request.method.toUpperCase();
      if (request.body !== undefined) body = typeof request.body === 'string' ? request.body : JSON.stringify(request.body);
    } else {
      method = 'POST';
      body = typeof request === 'string' ? request : JSON.stringify(request);
    }
  }
  const headers = {Accept: 'application/json'};
  if (body !== undefined) headers['Content-Type'] = 'application/json';

  const controller = new AbortController();
  let timedOut = false;
  let callerAborted = false;
  const timeoutMs = Number(options.timeout) > 0 ? Number(options.timeout) : 0;
  let timer = null;
  const onCallerAbort = () => {
    callerAborted = true;
    controller.abort();
  };
  if (options.signal) {
    if (options.signal.aborted) throw abortError();
    options.signal.addEventListener('abort', onCallerAbort, {once: true});
  }
  if (timeoutMs) {
    timer = setTimeout(() => {
      timedOut = true;
      controller.abort();
    }, timeoutMs);
  }

  try {
    let response;
    try {
      response = await fetch(path, {method, headers, body, signal: controller.signal});
    } catch (error) {
      if (error && error.name === 'AbortError') {
        if (callerAborted) throw abortError();
        if (timedOut) throw timeoutError();
        throw abortError();
      }
      if (timedOut) throw timeoutError();
      if (error instanceof TypeError) throw new Error('无法连接服务，请检查网络或确认后端已启动');
      throw error;
    }
    const raw = await response.text();
    let data = null;
    if (raw) {
      try {
        data = JSON.parse(raw);
      } catch {
        data = raw;
      }
    }
    if (!response.ok) {
      const detail = data && typeof data === 'object' ? data.detail : null;
      const error = new Error(normalizeApiError(response.status, detail ?? (typeof data === 'string' ? data : null)));
      error.status = response.status;
      error.data = data;
      throw error;
    }
    return data;
  } catch (error) {
    if (error && error.name === 'AbortError') {
      if (callerAborted) throw abortError();
      if (timedOut) throw timeoutError();
      throw error;
    }
    if (timedOut) throw timeoutError();
    throw error;
  } finally {
    if (timer) clearTimeout(timer);
    if (options.signal) options.signal.removeEventListener('abort', onCallerAbort);
  }
}

function isModelError(error) {
  if (!error) return false;
  if (error.status === 502 || error.status === 504) return true;
  const message = String(error.message || '');
  return /模型|API Key|连通|超时/.test(message);
}

function showToast(message) {
  const box = $('#toast');
  const text = $('#toast-text');
  if (!box || !text) return;
  clearTimeout(state.toastTimer);
  text.textContent = String(message);
  box.classList.remove('leaving');
  box.classList.add('show');
  const duration = Math.min(8000, Math.max(2600, String(message).length * 90));
  state.toastTimer = setTimeout(hideToast, duration);
}

function hideToast() {
  const box = $('#toast');
  if (!box) return;
  clearTimeout(state.toastTimer);
  box.classList.remove('show');
}

function toast(message) {
  showToast(message);
}

function showBanner(id, message, onRetry) {
  const host = $('#banners');
  if (!host) return;
  let node = host.querySelector(`[data-banner="${id}"]`);
  if (!node) {
    node = el('div', 'banner');
    node.dataset.banner = id;
    node.setAttribute('role', 'status');
  }
  const text = el('span', 'banner-text', message);
  node.replaceChildren(text);
  if (typeof onRetry === 'function') {
    const button = el('button', 'banner-retry', '重试');
    button.type = 'button';
    button.addEventListener('click', () => {
      button.disabled = true;
      onRetry();
    });
    node.append(button);
  }
  if (node.parentNode !== host) host.append(node);
}

function clearBanner(id) {
  const host = $('#banners');
  const node = host ? host.querySelector(`[data-banner="${id}"]`) : null;
  if (node) node.remove();
}

function draftKey(sid) {
  return `${DRAFT_PREFIX}${sid || 'new'}`;
}

function readDraft(sid) {
  try {
    return localStorage.getItem(draftKey(sid)) || '';
  } catch {
    return '';
  }
}

function writeDraft(sid, text) {
  try {
    const key = draftKey(sid);
    if (text) localStorage.setItem(key, text);
    else localStorage.removeItem(key);
  } catch {
    /* storage unavailable */
  }
}

function announce(message) {
  const region = $('#sr-status');
  if (!region || !message) return;
  region.textContent = '';
  setTimeout(() => {
    if (region.isConnected) region.textContent = String(message);
  }, 30);
}

function setHint(text) {
  const status = $('#status');
  if (status) status.textContent = text;
}

function formatNumber(value, digits = 2) {
  const number = Number(value);
  if (!Number.isFinite(number)) return '—';
  return number.toFixed(digits).replace(/\.0+$/, '').replace(/(\.\d*[1-9])0+$/, '$1');
}

function formatDurationMs(ms) {
  const number = Number(ms);
  if (!Number.isFinite(number) || number < 0) return '';
  if (number < 1000) return `${Math.round(number)} ms`;
  if (number < 60000) return `${(number / 1000).toFixed(number % 1000 === 0 ? 0 : 1)} 秒`;
  const minutes = Math.floor(number / 60000);
  const seconds = Math.round((number % 60000) / 1000);
  return `${minutes} 分 ${seconds} 秒`;
}

function formatClock(totalSeconds) {
  const safe = Math.max(0, Math.floor(totalSeconds));
  const minutes = String(Math.floor(safe / 60)).padStart(2, '0');
  const seconds = String(safe % 60).padStart(2, '0');
  return `${minutes}:${seconds}`;
}

function parseDate(value) {
  if (!value) return null;
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? null : date;
}

function formatDateTime(value) {
  const date = parseDate(value);
  if (!date) return '';
  return date.toLocaleString('zh-CN', {month: 'numeric', day: 'numeric', hour: '2-digit', minute: '2-digit'});
}

function formatRelativeTime(value) {
  const date = parseDate(value);
  if (!date) return '';
  const seconds = Math.max(0, Math.floor((Date.now() - date.getTime()) / 1000));
  if (seconds < 60) return '刚刚';
  if (seconds < 3600) return `${Math.floor(seconds / 60)} 分钟前`;
  if (seconds < 86400) return `${Math.floor(seconds / 3600)} 小时前`;
  if (seconds < 7 * 86400) return `${Math.floor(seconds / 86400)} 天前`;
  const now = new Date();
  if (date.getFullYear() === now.getFullYear()) return `${date.getMonth() + 1}月${date.getDate()}日`;
  return `${date.getFullYear()}年${date.getMonth() + 1}月${date.getDate()}日`;
}

function renderInline(text) {
  let value = String(text ?? '');
  const codeSpans = [];
  value = value.replace(/`([^`\n]+)`/g, (_, code) => {
    codeSpans.push(`<code>${escapeHtml(code)}</code>`);
    return `\u0000${codeSpans.length - 1}\u0000`;
  });
  const links = [];
  value = value.replace(/\[([^\]\n]+)\]\(([^)\s]+)\)/g, (match, label, url) => {
    const safe = sanitizeUrl(url);
    if (!safe) return match;
    links.push(`<a href="${escapeHtml(safe)}" target="_blank" rel="noopener noreferrer">${escapeHtml(label)}</a>`);
    return `\u0001${links.length - 1}\u0001`;
  });
  value = escapeHtml(value);
  value = value
    .replace(/~~([^~\n]+)~~/g, '<del>$1</del>')
    .replace(/\*\*([^*\n]+)\*\*/g, '<strong>$1</strong>')
    .replace(/__([^_\n]+)__/g, '<strong>$1</strong>')
    .replace(/\*([^*\n]+)\*/g, '<em>$1</em>')
    .replace(/(^|[\s(（])\_([^_\n]+)\_(?=$|[\s).,!?，。！？）])/g, '$1<em>$2</em>');
  value = value.replace(/\u0000(\d+)\u0000/g, (_, index) => codeSpans[Number(index)] || '');
  value = value.replace(/\u0001(\d+)\u0001/g, (_, index) => links[Number(index)] || '');
  return value;
}

function isTableDivider(line) {
  if (!line || !line.includes('-')) return false;
  const cells = splitTableRow(line);
  return cells.length > 0 && cells.every(cell => /^:?-{3,}:?$/.test(cell.trim()));
}

function splitTableRow(line) {
  let value = String(line || '').trim();
  if (value.startsWith('|')) value = value.slice(1);
  if (value.endsWith('|')) value = value.slice(0, -1);
  return value.split('|');
}

function renderListItemContent(text) {
  const match = /^\[([ xX])\]\s+(.*)$/.exec(text);
  if (match) {
    const checked = match[1].toLowerCase() === 'x';
    return `<span class="task-item"><input type="checkbox" disabled ${checked ? 'checked' : ''}>${renderInline(match[2])}</span>`;
  }
  return renderInline(text);
}

function renderListBlock(lines) {
  const items = lines.map(line => {
    const match = /^(\s*)([-*+]|\d+[.)])\s+(.*)$/.exec(line);
    if (!match) return null;
    return {
      indent: match[1].replace(/\t/g, '    ').length,
      ordered: /\d/.test(match[2]),
      text: match[3]
    };
  }).filter(Boolean);
  let html = '';
  const stack = [];
  for (const item of items) {
    while (stack.length && item.indent < stack[stack.length - 1].indent) {
      const node = stack.pop();
      html += `</li></${node.type}>`;
    }
    const top = stack[stack.length - 1];
    if (top && item.indent === top.indent && item.ordered === top.ordered) {
      html += '</li>';
    } else {
      if (top && item.indent === top.indent && item.ordered !== top.ordered) {
        const node = stack.pop();
        html += `</li></${node.type}>`;
      }
      const type = item.ordered ? 'ol' : 'ul';
      html += `<${type}>`;
      stack.push({indent: item.indent, type});
    }
    html += `<li>${renderListItemContent(item.text)}`;
  }
  while (stack.length) {
    const node = stack.pop();
    html += `</li></${node.type}>`;
  }
  return html;
}

function renderMarkdown(markdown) {
  const source = String(markdown ?? '').replace(/\r\n?/g, '\n');
  const lines = source.split('\n');
  const out = [];
  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    if (!line.trim()) {
      i++;
      continue;
    }
    const fence = /^\s*```([\w-]*)\s*$/.exec(line);
    if (fence) {
      const lang = fence[1] || 'text';
      i++;
      const code = [];
      while (i < lines.length && !/^\s*```\s*$/.test(lines[i])) {
        code.push(lines[i]);
        i++;
      }
      if (i < lines.length) i++;
      out.push(`<div class="code-block-wrap"><div class="code-lang"><span>${escapeHtml(lang)}</span><button type="button" class="code-copy" data-copy-code>复制</button></div><pre class="code-block"><code>${escapeHtml(code.join('\n'))}</code></pre></div>`);
      continue;
    }
    const heading = /^(#{1,6})\s+(.*)$/.exec(line);
    if (heading) {
      const level = heading[1].length;
      out.push(`<h${level}>${renderInline(heading[2].trim())}</h${level}>`);
      i++;
      continue;
    }
    if (/^\s*([-*_])(?:\s*\1){2,}\s*$/.test(line)) {
      out.push('<hr>');
      i++;
      continue;
    }
    if (/^\s*>/.test(line)) {
      const quote = [];
      while (i < lines.length && /^\s*>/.test(lines[i])) {
        quote.push(lines[i].replace(/^\s*>\s?/, ''));
        i++;
      }
      out.push(`<blockquote>${renderMarkdown(quote.join('\n'))}</blockquote>`);
      continue;
    }
    if (line.includes('|') && i + 1 < lines.length && isTableDivider(lines[i + 1])) {
      const headers = splitTableRow(line);
      const align = splitTableRow(lines[i + 1]).map(cell => {
        const value = cell.trim();
        if (value.startsWith(':') && value.endsWith(':')) return 'center';
        if (value.endsWith(':')) return 'right';
        return 'left';
      });
      i += 2;
      const rows = [];
      while (i < lines.length && lines[i].trim() && lines[i].includes('|') && !/^\s*```/.test(lines[i])) {
        rows.push(splitTableRow(lines[i]));
        i++;
      }
      let table = '<div class="table-wrap"><table><thead><tr>';
      headers.forEach((header, index) => {
        table += `<th align="${align[index] || 'left'}">${renderInline(header.trim())}</th>`;
      });
      table += '</tr></thead><tbody>';
      for (const row of rows) {
        table += '<tr>';
        headers.forEach((_, index) => {
          table += `<td align="${align[index] || 'left'}">${renderInline((row[index] || '').trim())}</td>`;
        });
        table += '</tr>';
      }
      table += '</tbody></table></div>';
      out.push(table);
      continue;
    }
    if (/^\s*([-*+]|(\d+[.)]))\s+/.test(line)) {
      const listLines = [];
      while (i < lines.length) {
        const current = lines[i];
        if (!current.trim()) break;
        if (/^\s*([-*+]|(\d+[.)]))\s+/.test(current)) {
          listLines.push(current);
          i++;
        } else if (/^\s{2,}\S/.test(current) && listLines.length) {
          listLines[listLines.length - 1] += ' ' + current.trim();
          i++;
        } else {
          break;
        }
      }
      out.push(renderListBlock(listLines));
      continue;
    }
    const paragraph = [];
    while (i < lines.length && lines[i].trim()) {
      const current = lines[i];
      if (/^\s*```/.test(current) || /^(#{1,6})\s+/.test(current) || /^\s*>/.test(current) ||
          /^\s*([-*_])(?:\s*\1){2,}\s*$/.test(current) || /^\s*([-*+]|(\d+[.)]))\s+/.test(current) ||
          (current.includes('|') && i + 1 < lines.length && isTableDivider(lines[i + 1]))) {
        break;
      }
      paragraph.push(current.trim());
      i++;
    }
    if (paragraph.length) out.push(`<p>${paragraph.map(renderInline).join('<br>')}</p>`);
    else i++;
  }
  return out.join('\n');
}

function messagesBox() {
  return $('#messages');
}

function isNearBottom() {
  const box = messagesBox();
  if (!box) return true;
  return box.scrollHeight - box.scrollTop - box.clientHeight < 40;
}

function scrollToBottom(behavior = 'auto') {
  const box = messagesBox();
  if (!box) return;
  try {
    box.scrollTo({top: box.scrollHeight, behavior});
  } catch {
    box.scrollTop = box.scrollHeight;
  }
  const button = $('#new-messages');
  if (button) button.hidden = true;
}

function afterContentChange(pinnedBefore, force = false) {
  if (force || pinnedBefore) scrollToBottom();
  else {
    const button = $('#new-messages');
    if (button) button.hidden = false;
  }
}

function clearRunTimer(card) {
  if (card && card._timerId) {
    clearInterval(card._timerId);
    card._timerId = null;
  }
}

function clearMessagesDom() {
  const box = messagesBox();
  if (!box) return;
  $$('.run-card', box).forEach(card => clearRunTimer(card));
  box.replaceChildren();
  const button = $('#new-messages');
  if (button) button.hidden = true;
}

function removeWelcome() {
  $$('.welcome, .messages-loading, .messages-empty', messagesBox() || document).forEach(node => node.remove());
}

async function copyText(text, okMessage = '已复制') {
  const value = String(text ?? '');
  if (!value) return;
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(value);
    } else {
      throw new Error('clipboard unavailable');
    }
    showToast(okMessage);
  } catch {
    try {
      const area = document.createElement('textarea');
      area.value = value;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.append(area);
      area.select();
      const ok = document.execCommand('copy');
      area.remove();
      showToast(ok ? okMessage : '复制失败，请手动选择文本复制');
    } catch {
      showToast('复制失败，请手动选择文本复制');
    }
  }
}

function appendMessage(role, content, opts = {}) {
  const box = messagesBox();
  if (!box) return null;
  removeWelcome();
  const pinnedBefore = opts.pinnedBefore !== undefined ? opts.pinnedBefore : isNearBottom();
  const article = el('article', `message ${role}`);
  article.setAttribute('role', role === 'error' ? 'alert' : 'group');
  article._rawText = content;
  const roleLabels = {user: '你', assistant: '智能体', error: '系统', notice: '提示'};
  const head = el('div', 'message-head');
  head.append(el('span', 'message-role', roleLabels[role] || role));
  if (opts.time) head.append(el('span', 'message-time', formatDateTime(opts.time)));
  article.append(head);

  if (role === 'assistant' && opts.markdown !== false) {
    if (String(content).length > 1200) {
      const details = el('details', 'long-answer');
      const summary = el('summary', '', `展开完整回复（约 ${String(content).length} 字）`);
      const preview = el('p', 'long-preview', String(content).slice(0, 180).replace(/\s+/g, ' ') + '…');
      const body = el('div', 'markdown-body');
      body.innerHTML = renderMarkdown(content);
      details.append(summary, preview, body);
      details.addEventListener('toggle', () => {
        preview.hidden = details.open;
      });
      article.append(details);
    } else {
      const body = el('div', 'markdown-body');
      body.innerHTML = renderMarkdown(content);
      article.append(body);
    }
  } else {
    article.append(el('div', 'message-text', content));
  }

  if (opts.actions !== false) {
    const actions = el('div', 'message-actions');
    const copyButton = el('button', 'message-action', '复制');
    copyButton.type = 'button';
    copyButton.addEventListener('click', () => copyText(content, role === 'assistant' ? '已复制回复' : '已复制内容'));
    actions.append(copyButton);
    if (role === 'user' && opts.allowEdit !== false) {
      const editButton = el('button', 'message-action', '编辑并重发');
      editButton.type = 'button';
      editButton.addEventListener('click', () => {
        const prompt = $('#prompt');
        if (!prompt || prompt.disabled) return;
        prompt.value = String(content);
        updatePromptMeta();
        saveCurrentDraft();
        prompt.focus();
        prompt.setSelectionRange(prompt.value.length, prompt.value.length);
        showToast('已填入输入框，可修改后重新发送');
      });
      actions.append(editButton);
    }
    if (role === 'assistant' && opts.allowRegenerate !== false) {
      const regenButton = el('button', 'message-action', '重新生成');
      regenButton.type = 'button';
      regenButton.addEventListener('click', () => regenerateFromMessage(article));
      actions.append(regenButton);
    }
    article.append(actions);
  }

  box.append(article);
  afterContentChange(pinnedBefore, !!opts.forceScroll);
  return article;
}

function appendPendingAssistant(label = '正在理解任务…') {
  const box = messagesBox();
  if (!box) return null;
  removeWelcome();
  const pinnedBefore = isNearBottom();
  const article = el('article', 'message assistant pending');
  article.setAttribute('role', 'status');
  article.setAttribute('aria-live', 'polite');
  const head = el('div', 'message-head');
  head.append(el('span', 'message-role', '智能体'));
  const body = el('div', 'pending-body');
  body.append(el('span', 'pending-label', label));
  const dots = el('span', 'pending-dots');
  dots.setAttribute('aria-hidden', 'true');
  dots.append(el('i'), el('i'), el('i'));
  body.append(dots);
  article.append(head, body);
  box.append(article);
  afterContentChange(pinnedBefore, false);
  return article;
}

function appendNotice(text, opts = {}) {
  const node = appendMessage('notice', text, {actions: false, ...opts});
  return node;
}

function appendErrorMessage(message, opts = {}) {
  const box = messagesBox();
  if (!box) return null;
  removeWelcome();
  const pinnedBefore = isNearBottom();
  const article = el('article', 'message error');
  article.setAttribute('role', 'alert');
  const head = el('div', 'message-head');
  head.append(el('span', 'message-role', '系统'));
  const body = el('div', 'message-text', message);
  article.append(head, body);
  const actions = el('div', 'message-actions');
  if (typeof opts.retry === 'function') {
    const retryButton = el('button', 'message-action', '重试');
    retryButton.type = 'button';
    retryButton.addEventListener('click', () => {
      retryButton.disabled = true;
      opts.retry();
    });
    actions.append(retryButton);
  }
  if (opts.edit) {
    const editButton = el('button', 'message-action', '编辑问题');
    editButton.type = 'button';
    editButton.addEventListener('click', () => {
      const prompt = $('#prompt');
      if (prompt && !prompt.disabled) {
        prompt.focus();
        prompt.setSelectionRange(prompt.value.length, prompt.value.length);
      }
    });
    actions.append(editButton);
  }
  if (opts.openModel) {
    const modelButton = el('button', 'message-action', '模型设置');
    modelButton.type = 'button';
    modelButton.addEventListener('click', () => openModelSettings(modelButton));
    actions.append(modelButton);
  }
  if (actions.childElementCount) article.append(actions);
  box.append(article);
  afterContentChange(pinnedBefore, !!opts.forceScroll);
  return article;
}

function skillById(id) {
  return state.skills.find(skill => skill.id === id) || null;
}

function skillName(id) {
  const skill = skillById(id);
  return skill ? skill.name : id;
}

function statusText(status) {
  return STATUS_LABELS[status] || status || '未知';
}

async function loadSkills(options = {}) {
  try {
    const skills = await api('/api/skills', undefined, {timeout: 15000});
    state.skills = Array.isArray(skills) ? skills : [];
    clearBanner('skills');
    renderSkills();
  } catch (error) {
    if (options.quiet) return;
    showBanner('skills', `Skill 目录加载失败：${error.message}`, () => loadSkills());
  }
}

function renderSkills() {
  const list = $('#skill-list');
  if (!list) return;
  const query = state.skillSearch.trim().toLowerCase();
  const filtered = state.skills.filter(skill => {
    if (state.skillFilter !== 'all' && skill.status !== state.skillFilter) return false;
    if (!query) return true;
    return `${skill.name || ''} ${skill.description || ''} ${skill.id || ''}`.toLowerCase().includes(query);
  });
  const total = state.skills.length;
  const count = $('#skill-count');
  if (count) count.textContent = filtered.length === total ? `(${total})` : `(${filtered.length}/${total})`;
  const clear = $('#skill-clear');
  if (clear) clear.hidden = !state.skillSearch;
  $$('.filter-tab').forEach(tab => {
    const active = tab.dataset.filter === state.skillFilter;
    tab.setAttribute('aria-pressed', active ? 'true' : 'false');
    tab.classList.toggle('active', active);
  });
  list.replaceChildren();
  if (!filtered.length) {
    list.append(el('p', 'skill-empty', state.skills.length ? '没有匹配的 Skill，试试其他关键词。' : '暂无已注册 Skill。'));
    return;
  }
  for (const skill of filtered) {
    const card = el('button', 'skill-card');
    card.type = 'button';
    card.dataset.skillId = skill.id;
    const head = el('div', 'skill-head');
    head.append(el('span', 'skill-name', skill.name || skill.id));
    head.append(el('span', `badge skill-status ${skill.status === 'ready' ? 'ready' : 'planned'}`, statusText(skill.status)));
    const desc = el('div', 'skill-desc', skill.description || '暂无描述');
    const meta = el('div', 'skill-meta');
    const stage = STAGE_LABELS[skill.stage] || `阶段 ${skill.stage}`;
    meta.append(el('span', 'tag', `阶段 · ${stage}`));
    if (skill.transport) meta.append(el('span', 'tag', String(skill.transport).toUpperCase()));
    if (skill.version) meta.append(el('span', 'tag', `v${skill.version}`));
    card.append(head, desc, meta);
    list.append(card);
  }
}

function formatSchemaText(value) {
  if (value === undefined || value === null || value === '') return '（无）';
  if (typeof value === 'string') return value;
  try {
    return JSON.stringify(value, null, 2);
  } catch {
    return String(value);
  }
}

function openSkillDetail(id, trigger) {
  const dialog = $('#skill-dialog');
  const skill = skillById(id);
  if (!dialog || !skill) return;
  state.activeSkillId = id;
  state.skillTrigger = trigger || document.activeElement;
  $('#skill-title').textContent = skill.name || skill.id;
  $('#skill-id').textContent = skill.id;
  $('#skill-desc').textContent = skill.description || '暂无描述';
  const meta = $('#skill-meta');
  const entries = [
    ['状态', statusText(skill.status)],
    ['阶段', STAGE_LABELS[skill.stage] || String(skill.stage || '—')],
    ['传输方式', skill.transport ? String(skill.transport).toUpperCase() : '—'],
    ['版本', skill.version ? `v${skill.version}` : '—']
  ];
  meta.replaceChildren();
  for (const [label, value] of entries) {
    const item = el('div', 'meta-item');
    item.append(el('dt', '', label), el('dd', '', value));
    meta.append(item);
  }
  const instructions = $('#skill-instructions');
  const inputSchema = $('#skill-input-schema');
  const outputSchema = $('#skill-output-schema');
  const cached = state.skillDetails.get(id);
  if (cached) {
    instructions.textContent = formatSchemaText(cached.instructions);
    inputSchema.textContent = formatSchemaText(cached.input_schema);
    outputSchema.textContent = formatSchemaText(cached.output_schema);
  } else {
    instructions.textContent = '加载中…';
    inputSchema.textContent = '加载中…';
    outputSchema.textContent = '加载中…';
  }
  if (!dialog.open) dialog.showModal();
  const closeButton = $('#skill-close');
  if (closeButton) closeButton.focus();
  if (cached) return;
  api(`/api/skills/${encodeURIComponent(id)}`, undefined, {timeout: 15000}).then(detail => {
    state.skillDetails.set(id, detail);
    if (!dialog.open || state.activeSkillId !== id) return;
    instructions.textContent = formatSchemaText(detail.instructions);
    inputSchema.textContent = formatSchemaText(detail.input_schema);
    outputSchema.textContent = formatSchemaText(detail.output_schema);
  }).catch(error => {
    if (!dialog.open || state.activeSkillId !== id) return;
    instructions.textContent = `加载 Skill 详情失败：${error.message}`;
    inputSchema.textContent = '—';
    outputSchema.textContent = '—';
  });
}

function closeSkillDetail() {
  const dialog = $('#skill-dialog');
  if (!dialog || !dialog.open) return;
  dialog.close();
}

function isSessionBusy(sid) {
  return !!sid && state.activities.has(sid);
}

function activityFor(sid) {
  return sid ? state.activities.get(sid) || null : null;
}

function setActivity(sid, activity) {
  if (!sid) return;
  if (activity) state.activities.set(sid, activity);
  else state.activities.delete(sid);
  updateChatHeader();
  renderSessions();
  syncComposerState();
}

function sortedSessions() {
  const query = state.sessionSearch.trim().toLowerCase();
  const rows = state.sessions.filter(session => {
    if (!query) return true;
    return String(session.title || '').toLowerCase().includes(query);
  });
  return rows.map((session, index) => ({session, index})).sort((a, b) => {
    const pinA = state.pinned.has(a.session.id) ? 0 : 1;
    const pinB = state.pinned.has(b.session.id) ? 0 : 1;
    if (pinA !== pinB) return pinA - pinB;
    return a.index - b.index;
  }).map(item => item.session);
}

function updateChatHeader() {
  const titleNode = $('#chat-title');
  let title = '新对话';
  if (state.sid) {
    const detail = state.sessionDetail;
    const fromList = state.sessions.find(session => session.id === state.sid);
    title = (detail && detail.title) || (fromList && fromList.title) || '材料设计会话';
  }
  if (titleNode) titleNode.textContent = title;
  document.title = state.sid ? `${title} · AlloyPilot` : 'AlloyPilot · 材料设计智能体工作台';
  const running = $('#chat-running');
  if (running) {
    const activity = activityFor(state.sid);
    running.hidden = !activity;
    if (activity) running.textContent = activity.kind === 'planning' ? '规划中' : '执行中';
  }
  const exportButton = $('#export-report');
  if (exportButton) exportButton.hidden = !canExportReport();
}

function canExportReport() {
  const box = messagesBox();
  if (!box) return false;
  return !!state.sid && !!box.querySelector('.message.user, .message.assistant, .plan-card, .run-card');
}

function renderSessions() {
  const list = $('#session-list');
  if (!list) return;
  list.replaceChildren();
  const sessions = sortedSessions();
  if (!sessions.length) {
    list.append(el('p', 'session-empty', state.sessionSearch.trim() ? '没有匹配的会话。' : '暂无历史会话，发送第一个问题即可自动创建。'));
    return;
  }
  for (const session of sessions) {
    const item = el('div', `session-item${session.id === state.sid ? ' active' : ''}`);
    item.dataset.sessionId = session.id;

    const main = el('button', 'session-main');
    main.type = 'button';
    main.dataset.action = 'select';
    const titleRow = el('span', 'session-title-row');
    titleRow.append(el('span', 'session-title', session.title || '材料设计会话'));
    if (state.pinned.has(session.id)) titleRow.append(el('span', 'session-pin', '置顶'));
    const meta = el('span', 'session-meta');
    meta.append(el('span', 'session-time', formatRelativeTime(session.created)));
    const badge = sessionBadge(session);
    if (badge) meta.append(el('span', badge.className, badge.text));
    main.append(titleRow, meta);

    const actions = el('div', 'session-actions');
    const pinButton = el('button', 'session-action', state.pinned.has(session.id) ? '取消置顶' : '置顶');
    pinButton.type = 'button';
    pinButton.dataset.action = 'pin';
    pinButton.setAttribute('aria-label', `${state.pinned.has(session.id) ? '取消置顶' : '置顶'}会话 ${session.title || ''}`);
    const renameButton = el('button', 'session-action', '重命名');
    renameButton.type = 'button';
    renameButton.dataset.action = 'rename';
    renameButton.setAttribute('aria-label', `重命名会话 ${session.title || ''}`);
    const deleteButton = el('button', 'session-action danger', '删除');
    deleteButton.type = 'button';
    deleteButton.dataset.action = 'delete';
    deleteButton.setAttribute('aria-label', `删除会话 ${session.title || ''}`);
    actions.append(pinButton, renameButton, deleteButton);
    item.append(main, actions);
    list.append(item);
  }
}

async function loadSessions(options = {}) {
  try {
    const sessions = await api('/api/sessions', undefined, {timeout: 15000});
    state.sessions = Array.isArray(sessions) ? sessions : [];
    clearBanner('sessions');
    renderSessions();
    updateChatHeader();
    return state.sessions;
  } catch (error) {
    if (!options.quiet) {
      showBanner('sessions', `会话列表加载失败：${error.message}`, () => loadSessions());
    }
    return null;
  }
}

async function createSession(title) {
  const payload = {title: String(title || '材料设计会话').trim().slice(0, 100) || '材料设计会话'};
  const created = await api('/api/sessions', payload, {timeout: 15000});
  state.sid = created.id;
  storeSid(state.sid);
  await loadSessions({quiet: true});
  updateChatHeader();
  return created.id;
}

function resetToEmptySession() {
  state.restoreSeq = (state.restoreSeq || 0) + 1;
  state.sid = null;
  storeSid(null);
  state.sessionDetail = null;
  state.timeline = [];
  state.hasTimeline = false;
  clearBanner('restore');
  clearBanner('running');
  clearBanner('suspended');
  clearMessagesDom();
  renderWelcome();
  setHint('空闲 · 可继续提问');
  updateChatHeader();
  syncComposerFromSession();
  renderSessions();
}

function closeSessionsDrawer(returnFocus = false) {
  const panel = $('#sessions-panel');
  const backdrop = $('#sessions-backdrop');
  const toggle = $('#toggle-sessions');
  if (!panel || !panel.classList.contains('drawer-open')) return;
  panel.classList.remove('drawer-open');
  if (backdrop) backdrop.hidden = true;
  if (toggle) toggle.setAttribute('aria-expanded', 'false');
  if (returnFocus && toggle) toggle.focus();
}

function openSessionsDrawer() {
  const panel = $('#sessions-panel');
  const backdrop = $('#sessions-backdrop');
  const toggle = $('#toggle-sessions');
  if (!panel) return;
  panel.classList.add('drawer-open');
  if (backdrop) backdrop.hidden = false;
  if (toggle) toggle.setAttribute('aria-expanded', 'true');
  const close = $('#sessions-close');
  if (close) close.focus();
}

function isMobileLayout() {
  return typeof window.matchMedia === 'function' && window.matchMedia('(max-width: 820px)').matches;
}

function closeSkillsDrawerOnMobile(returnFocus = false) {
  if (!isMobileLayout()) return;
  const panel = $('#skills-panel');
  const toggle = $('#toggle-skills');
  if (!panel || panel.classList.contains('collapsed')) return;
  panel.classList.add('collapsed');
  if (toggle) {
    toggle.setAttribute('aria-expanded', 'false');
    if (returnFocus) toggle.focus();
  }
}

function startRenameSession(item, session) {
  if (item.querySelector('.session-rename')) return;
  const main = item.querySelector('.session-main');
  const actions = item.querySelector('.session-actions');
  if (main) main.hidden = true;
  if (actions) actions.hidden = true;
  const wrap = el('div', 'session-rename');
  const input = document.createElement('input');
  input.type = 'text';
  input.className = 'session-rename-input';
  input.maxLength = 100;
  input.value = session.title || '';
  input.setAttribute('aria-label', '会话标题');
  const save = el('button', 'session-action', '保存');
  save.type = 'button';
  const cancel = el('button', 'session-action', '取消');
  cancel.type = 'button';
  wrap.append(input, save, cancel);
  item.append(wrap);
  input.focus();
  input.select();
  let finished = false;
  const restore = () => {
    if (finished) return;
    finished = true;
    wrap.remove();
    if (main) main.hidden = false;
    if (actions) actions.hidden = false;
    renderSessions();
  };
  const commit = async () => {
    if (finished) return;
    const title = input.value.trim();
    if (!title) {
      showToast('会话标题不能为空');
      input.focus();
      return;
    }
    if (title.length > 100) {
      showToast('会话标题不能超过 100 个字符');
      input.focus();
      return;
    }
    if (title === (session.title || '')) {
      restore();
      return;
    }
    finished = true;
    input.disabled = true;
    save.disabled = true;
    cancel.disabled = true;
    try {
      const updated = await api(`/api/sessions/${encodeURIComponent(session.id)}`, {method: 'PATCH', body: {title}}, {timeout: 15000});
      session.title = (updated && updated.title) || title;
      if (state.sessionDetail && state.sessionDetail.id === session.id) state.sessionDetail.title = session.title;
      finished = false;
      restore();
      updateChatHeader();
      showToast('会话已重命名');
    } catch (error) {
      finished = false;
      input.disabled = false;
      save.disabled = false;
      cancel.disabled = false;
      showToast(`重命名失败：${error.message}`);
      input.focus();
    }
  };
  save.addEventListener('click', commit);
  cancel.addEventListener('click', restore);
  input.addEventListener('keydown', event => {
    if (event.isComposing || event.keyCode === 229) return;
    if (event.key === 'Enter') {
      event.preventDefault();
      commit();
    } else if (event.key === 'Escape') {
      event.preventDefault();
      event.stopPropagation();
      restore();
    }
  });
}

async function deleteSession(session) {
  const confirmed = window.confirm(`删除会话「${session.title || '材料设计会话'}」？该会话的历史消息与运行记录都会被移除，且无法恢复。`);
  if (!confirmed) return;
  try {
    await api(`/api/sessions/${encodeURIComponent(session.id)}`, {method: 'DELETE'}, {timeout: 15000});
    state.pinned.delete(session.id);
    savePinned();
    state.sessions = state.sessions.filter(item => item.id !== session.id);
    if (state.sid === session.id) {
      stopPoller(session.id);
      state.activities.delete(session.id);
      resetToEmptySession();
    } else {
      renderSessions();
    }
    showToast('会话已删除');
  } catch (error) {
    showToast(`删除失败：${error.message}`);
  }
}

function handleSessionListClick(event) {
  const item = event.target.closest('.session-item');
  if (!item) return;
  const session = state.sessions.find(row => row.id === item.dataset.sessionId);
  if (!session) return;
  const actionNode = event.target.closest('[data-action]');
  const action = actionNode ? actionNode.dataset.action : 'select';
  if (action === 'pin') {
    if (state.pinned.has(session.id)) state.pinned.delete(session.id);
    else state.pinned.add(session.id);
    savePinned();
    renderSessions();
  } else if (action === 'rename') {
    startRenameSession(item, session);
  } else if (action === 'delete') {
    deleteSession(session);
  } else if (action === 'select') {
    if (session.id === state.sid) {
      closeSessionsDrawer(true);
      return;
    }
    closeSessionsDrawer(false);
    selectSession(session.id);
  }
}

function modeLabel(mode) {
  if (mode === 'openai') return '模型规划';
  if (mode === 'google') return 'Google';
  if (mode === 'demo') return '本地演示模式';
  return mode || '未配置';
}

async function loadConfig() {
  const badge = $('#mode-badge');
  try {
    const config = await api('/api/config', undefined, {timeout: 15000});
    state.config = config;
    clearBanner('config');
    if (badge) {
      const mode = config && config.mode;
      const model = config && config.model;
      const domain = config && config.domain;
      if (mode === 'openai') badge.textContent = `模型规划 · ${model || '未命名模型'}`;
      else if (mode === 'google') badge.textContent = `Google · ${model || '未命名模型'}`;
      else badge.textContent = '本地演示模式';
      badge.title = `当前运行模式：${modeLabel(mode)}${domain ? ` · 领域：${domain}` : ''}`;
      badge.classList.toggle('ready', mode !== 'demo' && !!mode);
    }
  } catch (error) {
    if (badge) {
      badge.textContent = '状态未知';
      badge.title = '运行配置加载失败';
      badge.classList.remove('ready');
    }
    showBanner('config', `运行配置加载失败：${error.message}`, () => loadConfig());
  }
}

function setModelFeedback(text, isError = false) {
  const node = $('#model-feedback');
  if (!node) return;
  node.textContent = text || '';
  node.classList.toggle('error', !!isError);
}

function setModelFormBusy(busy) {
  state.modelBusy = !!busy;
  const form = $('#model-form');
  if (!form) return;
  form.setAttribute('aria-busy', busy ? 'true' : 'false');
  ['#model-url', '#model-key', '#model-name', '#model-test', '#model-save'].forEach(selector => {
    const control = $(selector);
    if (control) control.disabled = busy;
  });
  const save = $('#model-save');
  if (save) save.textContent = busy ? '处理中…' : '保存并应用';
}

function validateModelForm() {
  const baseUrl = ($('#model-url')?.value || '').trim();
  const apiKey = ($('#model-key')?.value || '').trim();
  const modelName = ($('#model-name')?.value || '').trim();
  if (!baseUrl) {
    setModelFeedback('请填写 Base URL，例如 https://api.example.com/v1', true);
    $('#model-url')?.focus();
    return null;
  }
  try {
    const parsed = new URL(baseUrl);
    if (parsed.protocol !== 'http:' && parsed.protocol !== 'https:') {
      setModelFeedback('Base URL 需要以 http:// 或 https:// 开头。', true);
      $('#model-url')?.focus();
      return null;
    }
  } catch {
    setModelFeedback('Base URL 格式不正确，请填写完整地址，例如 https://api.example.com/v1', true);
    $('#model-url')?.focus();
    return null;
  }
  if (!apiKey && !state.modelHasKey) {
    setModelFeedback('请填写 API Key。', true);
    $('#model-key')?.focus();
    return null;
  }
  if (!modelName) {
    setModelFeedback('请填写模型名称。', true);
    $('#model-name')?.focus();
    return null;
  }
  return {base_url: baseUrl, api_key: apiKey, model_name: modelName};
}

async function openModelSettings(trigger) {
  const dialog = $('#model-dialog');
  const form = $('#model-form');
  if (!dialog || !form) return;
  state.modelTrigger = trigger || document.activeElement;
  state.modelHasKey = false;
  form.reset();
  setModelFeedback('正在加载当前配置…', false);
  setModelFormBusy(true);
  if (!dialog.open) dialog.showModal();
  try {
    const settings = await api('/api/model-settings', undefined, {timeout: 15000});
    state.modelHasKey = !!settings.has_api_key;
    $('#model-url').value = settings.base_url || '';
    $('#model-name').value = settings.model_name || '';
    const key = $('#model-key');
    key.value = '';
    key.placeholder = state.modelHasKey ? '已保存密钥，留空保留' : '输入 API Key';
    setModelFeedback(`当前模式：${modeLabel(settings.mode)}${settings.has_api_key ? ' · 已保存密钥' : ' · 尚未保存密钥'}`, false);
    setModelFormBusy(false);
    $('#model-url')?.focus();
  } catch (error) {
    setModelFeedback(`加载模型设置失败：${error.message}`, true);
    setModelFormBusy(false);
  }
}

function closeModelSettings() {
  const dialog = $('#model-dialog');
  if (dialog && dialog.open) dialog.close();
}

async function modelAction(test) {
  if (state.modelBusy) return;
  const payload = validateModelForm();
  if (!payload) return;
  setModelFormBusy(true);
  setModelFeedback(test ? '正在测试连通性…' : '正在保存配置…', false);
  try {
    if (test) {
      const result = await api('/api/model-settings/test', payload, {timeout: 60000});
      setModelFeedback(result.message || '模型连通性测试成功', false);
    } else {
      const result = await api('/api/model-settings', payload, {timeout: 20000});
      state.modelHasKey = true;
      const key = $('#model-key');
      if (key) {
        key.value = '';
        key.placeholder = '已保存密钥，留空保留';
      }
      setModelFeedback(result.message || '配置已保存并立即生效', false);
      await loadConfig();
      showToast('模型配置已保存并生效');
    }
  } catch (error) {
    setModelFeedback(error.message || (test ? '模型测试失败' : '保存配置失败'), true);
  } finally {
    setModelFormBusy(false);
  }
}

function bindModelDialog() {
  const dialog = $('#model-dialog');
  const form = $('#model-form');
  const close = $('#model-close');
  const test = $('#model-test');
  if (close) close.addEventListener('click', closeModelSettings);
  if (test) test.addEventListener('click', () => modelAction(true));
  if (form) {
    form.addEventListener('submit', event => {
      event.preventDefault();
      modelAction(false);
    });
  }
  if (dialog) {
    dialog.addEventListener('close', () => {
      const key = $('#model-key');
      if (key) key.value = '';
      setModelFeedback('', false);
      setModelFormBusy(false);
      if (state.modelTrigger && typeof state.modelTrigger.focus === 'function') {
        state.modelTrigger.focus();
      }
      state.modelTrigger = null;
    });
    dialog.addEventListener('click', event => {
      if (event.target === dialog) closeModelSettings();
    });
  }
}

function candidatePlannedSteps(candidate) {
  const steps = Array.isArray(candidate?.steps) ? candidate.steps : [];
  return steps.filter(id => {
    const skill = skillById(id);
    return !skill || skill.status !== 'ready';
  });
}

function candidateWarnings(candidate) {
  const steps = Array.isArray(candidate?.steps) ? candidate.steps : [];
  const planned = steps.filter(id => {
    const skill = skillById(id);
    return skill && skill.status !== 'ready';
  });
  const unknown = steps.filter(id => !skillById(id));
  const warnings = [];
  if (planned.length) {
    warnings.push(`包含待实现能力（${planned.map(id => `「${skillName(id)}」`).join('、')}）：执行后会返回占位说明，不会产生真实预测或实验结论。`);
  }
  if (unknown.length) {
    warnings.push(`包含未注册 Skill：${unknown.join('、')}。`);
  }
  return warnings;
}

function recommendedCandidateIndex(candidates) {
  if (!Array.isArray(candidates) || !candidates.length) return -1;
  let bestIndex = 0;
  let bestScore = null;
  candidates.forEach((candidate, index) => {
    const planned = candidatePlannedSteps(candidate).length;
    const score = [planned, Number(candidate?.rounds) || 1, Array.isArray(candidate?.steps) ? candidate.steps.length : 0, index];
    if (!bestScore || score[0] < bestScore[0] || (score[0] === bestScore[0] && (score[1] < bestScore[1] ||
        (score[1] === bestScore[1] && (score[2] < bestScore[2] || (score[2] === bestScore[2] && score[3] < bestScore[3])))))) {
      bestScore = score;
      bestIndex = index;
    }
  });
  return bestIndex;
}

function recommendReason(candidate) {
  const planned = candidatePlannedSteps(candidate).length;
  const rounds = Number(candidate?.rounds) || 1;
  const readiness = planned === 0 ? '全部步骤已就绪' : `含 ${planned} 项待实现能力`;
  return `推荐：${readiness} · ${rounds} 轮`;
}

function buildStepChips(candidate) {
  const chips = el('div', 'step-chips');
  const steps = Array.isArray(candidate?.steps) ? candidate.steps : [];
  if (!steps.length) {
    chips.append(el('span', 'muted', '未指定步骤'));
    return chips;
  }
  steps.forEach((skillId, index) => {
    if (index > 0) {
      const arrow = el('span', 'step-arrow', '→');
      arrow.setAttribute('aria-hidden', 'true');
      chips.append(arrow);
    }
    const skill = skillById(skillId);
    const ready = !!skill && skill.status === 'ready';
    const chip = el('button', `skill-chip ${ready ? 'ready' : 'planned'}`);
    chip.type = 'button';
    chip.dataset.skillId = skillId;
    chip.title = `${skillId} · ${skill ? statusText(skill.status) : '未注册'}`;
    chip.append(el('span', 'chip-label', skillName(skillId)));
    chip.append(el('span', 'chip-state', ready ? '已就绪' : (skill ? '待实现' : '未注册')));
    chip.addEventListener('click', event => {
      event.preventDefault();
      event.stopPropagation();
      if (skill) openSkillDetail(skillId, chip);
      else showToast(`未找到 Skill：${skillId}`);
    });
    chips.append(chip);
  });
  return chips;
}

function setPlanStatus(card, text, isError = false, actions = []) {
  const status = card ? card.querySelector('.plan-status') : null;
  if (!status) return;
  status.classList.toggle('error', !!isError);
  status.replaceChildren();
  status.append(el('span', '', text));
  for (const action of actions) {
    const button = el('button', 'message-action', action.label);
    button.type = 'button';
    button.addEventListener('click', action.onClick);
    status.append(button);
  }
}

function syncPlanCardButtons(card) {
  if (!card || !card.isConnected) return;
  if (card.classList.contains('plan-confirmed') || card.classList.contains('plan-dismissed')) return;
  const busy = isSessionBusy(state.sid);
  const confirm = card.querySelector('.confirm-btn');
  if (confirm && !confirm.dataset.executing) {
    confirm.disabled = busy || !(card._candidates && card._candidates.length);
  }
  const replan = card.querySelector('.replan-btn');
  if (replan && !replan.dataset.executing) replan.disabled = busy;
  const dismiss = card.querySelector('.dismiss-plan-btn');
  if (dismiss && !dismiss.dataset.executing) dismiss.disabled = !(card._plan && card._plan.id);
}

function syncAllPlanButtons() {
  $$('.plan-card').forEach(syncPlanCardButtons);
}

function selectedCandidateForCard(card) {
  if (!card) return null;
  const checked = card.querySelector('input[type="radio"]:checked');
  const key = checked ? checked.value : card._selectedKey;
  const candidates = card._candidates || [];
  return candidates.find((candidate, index) => String(candidate.id ?? index + 1) === String(key)) || candidates[0] || null;
}

function createPlanCard(plan) {
  const candidates = Array.isArray(plan.candidates) ? plan.candidates : [];
  const card = el('article', 'plan-card');
  if (plan.id !== undefined && plan.id !== null) card.dataset.planId = String(plan.id);
  card._plan = {...plan, status: plan.status || 'pending'};
  card._candidates = candidates;
  const head = el('div', 'plan-head');
  head.append(el('strong', '', '候选工作流'));
  head.append(el('span', 'muted', plan.planner ? `由 ${plan.planner} 生成` : '由智能体生成'));
  card.append(head);
  const catalogSize = Array.isArray(plan.catalog) ? plan.catalog.length : state.skills.length;
  card.append(el('p', 'plan-summary', candidates.length
    ? `已检索 ${catalogSize} 个智能体介绍，生成 ${candidates.length} 个候选方案。选择一个方案后点击下方按钮确认执行。`
    : '暂未生成候选方案，请重新规划或换一种表述。'));

  const recommendedIndex = recommendedCandidateIndex(candidates);
  const selectedIndex = recommendedIndex >= 0 ? recommendedIndex : 0;
  const list = el('div', 'plan-candidates');
  list.setAttribute('role', 'radiogroup');
  list.setAttribute('aria-label', '候选方案');
  state.planGroupSeq = (state.planGroupSeq || 0) + 1;
  const groupName = `plan-choice-${plan.id ?? 'local'}-${state.planGroupSeq}`;
  candidates.forEach((candidate, index) => {
    const key = String(candidate.id ?? index + 1);
    const wrap = el('label', `candidate${index === selectedIndex ? ' selected' : ''}`);
    wrap.dataset.candidateKey = key;
    const candidateHead = el('div', 'candidate-head');
    const choice = el('span', 'candidate-choice');
    const radio = document.createElement('input');
    radio.type = 'radio';
    radio.name = groupName;
    radio.value = key;
    radio.checked = index === selectedIndex;
    radio.setAttribute('aria-label', `选择方案：${candidate.name || `候选方案 ${index + 1}`}`);
    radio.addEventListener('change', () => {
      if (!radio.checked) return;
      card._selectedKey = key;
      $$('.candidate', list).forEach(node => node.classList.toggle('selected', node.dataset.candidateKey === key));
    });
    choice.append(radio);
    candidateHead.append(choice, el('strong', 'candidate-name', candidate.name || `候选方案 ${index + 1}`));
    if (index === recommendedIndex) candidateHead.append(el('span', 'recommend-badge', recommendReason(candidate)));
    candidateHead.append(el('span', 'tag', `${Number(candidate.rounds) || 1} 轮`));
    wrap.append(candidateHead);
    if (candidate.reason) wrap.append(el('p', 'candidate-reason', candidate.reason));
    const warnings = candidateWarnings(candidate);
    if (warnings.length) {
      const note = el('div', 'capability-note');
      note.setAttribute('role', 'note');
      note.append(el('strong', '', '能力提示'), el('span', '', ` ${warnings.join(' ')}`));
      wrap.append(note);
    }
    wrap.append(buildStepChips(candidate));
    list.append(wrap);
  });
  if (candidates.length) card.append(list);

  const controls = el('div', 'plan-controls');
  const confirm = el('button', 'primary confirm-btn', '确认并执行所选方案');
  confirm.type = 'button';
  confirm.disabled = !candidates.length;
  confirm.addEventListener('click', () => executePlanSelection(card, confirm));
  const replan = el('button', 'ghost replan-btn', '重新规划');
  replan.type = 'button';
  replan.addEventListener('click', () => replanPlan(card, replan));
  const dismiss = el('button', 'ghost dismiss-plan-btn', '暂不执行');
  dismiss.type = 'button';
  dismiss.disabled = !(plan.id !== undefined && plan.id !== null);
  dismiss.addEventListener('click', () => dismissPlanCard(card, dismiss));
  controls.append(confirm, replan, dismiss);
  card.append(controls);
  const status = el('p', 'plan-status');
  status.setAttribute('role', 'status');
  card.append(status);

  const selectedCandidate = candidates[selectedIndex];
  card._selectedKey = selectedCandidate ? String(selectedCandidate.id ?? selectedIndex + 1) : '';
  syncPlanCardButtons(card);
  return card;
}

function buildConfirmedPlanCard(plan, candidate) {
  const card = el('article', 'plan-card plan-confirmed');
  if (plan && plan.id !== undefined && plan.id !== null) card.dataset.planId = String(plan.id);
  card._plan = plan ? {...plan, status: 'confirmed', chosen: candidate} : {status: 'confirmed'};
  card._candidates = candidate ? [candidate] : [];
  const head = el('div', 'plan-head');
  head.append(el('strong', '', '已确认方案'));
  head.append(el('span', 'badge ready', '已确认'));
  card.append(head);
  if (candidate) {
    const titleRow = el('div', 'plan-confirmed-title');
    titleRow.append(el('strong', '', candidate.name || '候选方案'));
    titleRow.append(el('span', 'tag', `${Number(candidate.rounds) || 1} 轮`));
    card.append(titleRow);
    if (candidate.reason) card.append(el('p', 'candidate-reason', candidate.reason));
    card.append(buildStepChips(candidate));
  } else {
    card.append(el('p', 'muted', '方案已确认执行。'));
  }
  return card;
}

function transformPlanConfirmed(card, plan, candidate) {
  if (!card) return;
  card.className = 'plan-card plan-confirmed';
  card._plan = {...plan, status: 'confirmed', chosen: candidate};
  card._candidates = [candidate];
  card.replaceChildren();
  const head = el('div', 'plan-head');
  head.append(el('strong', '', '已确认方案'), el('span', 'badge ready', '已确认'));
  card.append(head);
  const titleRow = el('div', 'plan-confirmed-title');
  titleRow.append(el('strong', '', candidate.name || '候选方案'), el('span', 'tag', `${Number(candidate.rounds) || 1} 轮`));
  card.append(titleRow);
  if (candidate.reason) card.append(el('p', 'candidate-reason', candidate.reason));
  card.append(buildStepChips(candidate));
}

function transformPlanDismissed(card, text) {
  if (!card) return;
  card.className = 'plan-card plan-dismissed';
  if (card._plan) card._plan.status = 'dismissed';
  card.replaceChildren();
  const head = el('div', 'plan-head');
  head.append(el('strong', '', '方案未执行'), el('span', 'badge', '已忽略'));
  card.append(head, el('p', 'muted', text || '已忽略该方案，可继续在下方输入提问或重新规划。'));
}

function buildDismissedPlanCard(plan) {
  const card = el('article', 'plan-card plan-dismissed');
  if (plan && plan.id !== undefined && plan.id !== null) card.dataset.planId = String(plan.id);
  card._plan = plan ? {...plan, status: 'dismissed'} : {status: 'dismissed'};
  card._candidates = Array.isArray(plan?.candidates) ? plan.candidates : [];
  const head = el('div', 'plan-head');
  head.append(el('strong', '', '方案未执行'), el('span', 'badge', '已忽略'));
  card.append(head, el('p', 'muted', `已忽略 ${card._candidates.length || '该'} 个候选方案，未创建执行任务。`));
  return card;
}

async function executePlanSelection(card, button) {
  const plan = card._plan;
  const candidate = selectedCandidateForCard(card);
  if (!plan || !candidate) {
    showToast('请先选择一个候选方案');
    return;
  }
  if (!state.sid) {
    showToast('会话尚未创建，请重新提问');
    return;
  }
  if (isSessionBusy(state.sid)) {
    showToast('当前会话已有任务运行，请等待完成或先停止');
    return;
  }
  const sid = state.sid;
  const replan = card.querySelector('.replan-btn');
  const dismiss = card.querySelector('.dismiss-plan-btn');
  button.dataset.executing = 'true';
  button.disabled = true;
  button.textContent = '正在启动任务…';
  if (replan) replan.disabled = true;
  if (dismiss) dismiss.disabled = true;
  setPlanStatus(card, '正在确认方案并创建任务…', false);
  try {
    const result = await api(`/api/plans/${encodeURIComponent(plan.id)}/confirm`, {candidate_id: candidate.id}, {timeout: 30000});
    const runId = result && result.id;
    if (!runId) throw new Error('服务未返回任务编号，请刷新会话查看执行状态');
    plan.status = 'confirmed';
    plan.chosen = candidate;
    transformPlanConfirmed(card, plan, candidate);
    state.activities.set(sid, {kind: 'running', runId, progressLabel: '准备中…'});
    syncComposerState();
    updateChatHeader();
    const initialRun = {
      id: runId,
      session_id: sid,
      status: 'running',
      input: {...(plan.request || {}), steps: candidate.steps || [], rounds: candidate.rounds || 1},
      result: null,
      error: null,
      created: new Date().toISOString(),
      events: []
    };
    const pinnedBefore = isNearBottom();
    const runCard = buildRunCard(initialRun, sid);
    const box = messagesBox();
    if (box) box.append(runCard);
    afterContentChange(pinnedBefore, false);
    startRunPoll(runId, sid, runCard);
    setHint('执行中 · 准备中…');
    announce(`已开始执行方案：${candidate.name || '候选方案'}`);
    showToast('任务已开始执行');
    loadSessions({quiet: true});
  } catch (error) {
    button.dataset.executing = '';
    button.textContent = '确认并执行所选方案';
    if (replan) replan.disabled = false;
    if (dismiss) dismiss.disabled = false;
    syncPlanCardButtons(card);
    const actions = isModelError(error) ? [{label: '模型设置', onClick: () => openModelSettings(button)}] : [];
    if (error.status === 409 && /已经确认|已忽略/.test(error.message || '')) {
      setPlanStatus(card, `方案状态已变化：${error.message}。正在刷新会话。`, true);
      syncComposerState();
      setTimeout(() => {
        if (state.sid === sid) reloadCurrentSession();
      }, 400);
    } else {
      setPlanStatus(card, `启动失败：${error.message}`, true, actions);
      announce(`启动任务失败：${error.message}`);
      showToast(`启动失败：${error.message}`);
    }
  }
}

async function dismissPlanCard(card, button) {
  const plan = card._plan;
  if (!plan || plan.id === undefined || plan.id === null) {
    showToast('方案尚未保存，无法忽略');
    return;
  }
  if (button.dataset.executing) return;
  button.dataset.executing = 'true';
  button.disabled = true;
  button.textContent = '正在忽略…';
  try {
    await api(`/api/plans/${encodeURIComponent(plan.id)}/dismiss`, {method: 'POST'}, {timeout: 15000});
    transformPlanDismissed(card, '已忽略该方案，可继续在下方输入提问或重新规划。');
    showToast('已暂不执行该方案');
    announce('已忽略该方案');
  } catch (error) {
    button.dataset.executing = '';
    button.textContent = '暂不执行';
    syncPlanCardButtons(card);
    setPlanStatus(card, `操作失败：${error.message}`, true);
    showToast(`操作失败：${error.message}`);
  }
}

async function replanPlan(card, button) {
  const plan = card._plan;
  const request = plan && plan.request ? plan.request : {};
  const message = request.message || '';
  if (!message) {
    showToast('缺少原始任务描述，无法重新规划');
    return;
  }
  const sid = state.sid;
  if (!sid || isSessionBusy(sid)) {
    showToast('当前会话已有任务进行中，请等待完成或先停止');
    return;
  }
  if (button.dataset.executing) return;
  const controller = new AbortController();
  state.activities.set(sid, {kind: 'planning', action: 'replan', controller});
  button.dataset.executing = 'true';
  button.textContent = '正在重新规划…';
  syncComposerState();
  updateChatHeader();
  setPlanStatus(card, '正在重新规划候选方案…', false);
  setHint('正在重新规划…');
  announce('正在重新规划候选方案');
  const payload = {session_id: sid, message, rounds: Number(request.rounds) || 2, silent: true};
  if (request.scenario) payload.scenario = request.scenario;
  if (request.goals) payload.goals = request.goals;
  try {
    const data = await api('/api/plans', payload, {signal: controller.signal, timeout: 95000});
    if (state.sid === sid) {
      if (data && data.kind === 'workflow' && data.id) {
        if (plan.id !== undefined && plan.id !== null) {
          api(`/api/plans/${encodeURIComponent(plan.id)}/dismiss`, {method: 'POST'}, {timeout: 10000}).then(() => {
            if (card.isConnected) transformPlanDismissed(card, '已重新规划，原方案已忽略。');
          }).catch(() => {});
        }
        const pinnedBefore = isNearBottom();
        renderPlanResult(data, sid, {pinnedBefore});
        setHint('已生成新的候选方案');
        announce('已重新生成候选方案');
      } else {
        const reply = (data && data.reply) || '已根据当前任务重新给出说明。';
        appendMessage('assistant', reply, {allowRegenerate: true});
        setHint('已回复');
        announce('已重新规划并回复');
      }
      loadSessions({quiet: true});
    }
  } catch (error) {
    if (card.isConnected) {
      if (error.name === 'AbortError') {
        setPlanStatus(card, '已取消重新规划。', false);
        setHint('已取消');
        announce('已取消重新规划');
      } else {
        setPlanStatus(card, `重新规划失败：${error.message}`, true,
          isModelError(error) ? [{label: '模型设置', onClick: () => openModelSettings(button)}] : []);
        setHint('执行失败 · 可重试');
        announce(`重新规划失败：${error.message}`);
        showToast(`重新规划失败：${error.message}`);
      }
    }
  } finally {
    if (state.activities.get(sid) && state.activities.get(sid).controller === controller) {
      state.activities.delete(sid);
    }
    button.dataset.executing = '';
    button.textContent = '重新规划';
    if (card.isConnected) syncPlanCardButtons(card);
    syncComposerState();
    updateChatHeader();
  }
}

function renderPlanResult(data, sid, opts = {}) {
  if (!data) {
    appendNotice('智能体没有返回内容，请换一种表述重试。');
    return;
  }
  const pinnedBefore = opts.pinnedBefore !== undefined ? opts.pinnedBefore : isNearBottom();
  const hasWorkflow = data.kind === 'workflow' && Array.isArray(data.candidates) && data.candidates.length > 0;
  const reply = data.reply || (hasWorkflow ? '已生成候选工作流，请选择一个方案确认执行。' : '已收到你的问题，但暂未生成可执行方案。');
  if (hasWorkflow) {
    appendMessage('assistant', reply, {allowRegenerate: false, pinnedBefore});
    const plan = {...data, status: 'pending', chosen: null, created: new Date().toISOString()};
    const card = createPlanCard(plan);
    const box = messagesBox();
    if (box) box.append(card);
    afterContentChange(pinnedBefore, false);
  } else {
    appendMessage('assistant', reply, {allowRegenerate: true, pinnedBefore});
  }
  updateChatHeader();
}

const POLL_MAX_FAILURES = 10;

function isTerminalRunStatus(status) {
  return status === 'completed' || status === 'failed' || status === 'cancelled';
}

function isSettledRunStatus(status) {
  return isTerminalRunStatus(status) || status === 'suspended';
}

function backgroundInfo(run) {
  const suspended = run && run.result && run.result.suspended;
  const background = suspended && suspended.background;
  return background && typeof background === 'object' ? background : null;
}

function backgroundStatus(run) {
  const info = backgroundInfo(run);
  return info && info.status ? info.status : null;
}

function isBackgroundActive(run) {
  const status = backgroundStatus(run);
  return status === 'running' || status === 'ready';
}

function isRunSettled(run) {
  if (!run) return true;
  if (isTerminalRunStatus(run.status)) return true;
  return run.status === 'suspended' && !isBackgroundActive(run);
}

function runStateText(status, run) {
  if (status === 'completed') return '执行完成';
  if (status === 'failed') return '执行失败';
  if (status === 'cancelled') return '已取消';
  if (status === 'suspended') {
    const bg = backgroundStatus(run);
    if (bg === 'running') return '后台运行中';
    if (bg === 'ready') return '后台已返回，等待继续';
    if (bg === 'interrupted') return '已挂起 · 后台已中断';
    return '已自动挂起';
  }
  return '工作流执行中…';
}

function suspendedBannerText(run) {
  const bg = backgroundStatus(run);
  if (bg === 'running') return '超时的 Skill 正在后台继续运行，返回结果后会自动继续剩余步骤；也可以继续提问，或在执行卡片中恢复执行/跳过步骤/停止任务';
  if (bg === 'ready') return '后台 Skill 已返回结果，当前会话空闲后会自动继续剩余步骤；也可以继续提问，或在执行卡片中恢复执行/跳过步骤/停止任务';
  if (bg === 'interrupted') return '后台任务已中断（服务重启或已手动处理），可在执行卡片中恢复执行/跳过步骤/停止任务';
  return '当前会话有已挂起的任务，可继续提问，或在执行卡片中恢复执行/跳过步骤/停止任务';
}

function suspendedHintText(run) {
  const bg = backgroundStatus(run);
  if (bg === 'running') return '后台运行中 · 可继续提问或恢复执行';
  if (bg === 'ready') return '后台已返回 · 等待自动继续';
  if (bg === 'interrupted') return '已挂起 · 后台已中断，可恢复执行';
  return '已挂起 · 可继续提问或恢复执行';
}

function sessionBadge(session) {
  if (session.running || isSessionBusy(session.id)) return {text: '执行中', className: 'session-badge'};
  if (!session.suspended) return null;
  if (session.background === 'running') return {text: '后台运行中', className: 'session-badge background'};
  if (session.background === 'ready') return {text: '后台已返回', className: 'session-badge background'};
  return {text: '已挂起', className: 'session-badge suspended'};
}

function safeJson(value) {
  try {
    return JSON.stringify(value, null, 2);
  } catch {
    return String(value);
  }
}

function stageResultState(result) {
  const status = result && result.status;
  if (status === 'not_implemented') return {stateClass: 'pending', label: '待实现'};
  if (status === 'skipped') return {stateClass: 'skipped', label: '已跳过'};
  if (status === 'needs_input') return {stateClass: 'warn', label: '需补充输入'};
  if (status === 'error' || status === 'failed') return {stateClass: 'failed', label: '失败'};
  return {stateClass: 'done', label: '已完成'};
}

function initRunShell(card) {
  const head = el('div', 'run-head');
  const headMain = el('div', 'run-head-main');
  headMain.append(el('strong', '', '执行进度'));
  const stateNode = el('span', 'run-state', '工作流执行中…');
  headMain.append(stateNode);
  const idNode = el('span', 'run-id', `#${String(card.dataset.runId).slice(0, 8)}`);
  idNode.title = `运行 ID：${card.dataset.runId}`;
  head.append(headMain, idNode);

  const metrics = el('div', 'run-metrics');
  const progressLabel = el('span', 'run-progress-label', '准备中…');
  const timer = el('span', 'run-timer', '已用时 00:00');
  metrics.append(progressLabel, timer);
  const bar = el('div', 'run-progress-bar');
  bar.setAttribute('aria-hidden', 'true');
  const fill = el('span', 'run-progress-fill');
  fill.style.width = '0%';
  bar.append(fill);
  const timeline = el('div', 'run-timeline');
  const poll = el('div', 'poll-status');
  poll.hidden = true;
  poll.setAttribute('role', 'status');
  const result = el('div', 'run-result');
  const actions = el('div', 'run-actions');
  actions.hidden = true;
  card.append(head, metrics, bar, timeline, poll, result, actions);
  card._ui = {state: stateNode, progressLabel, timer, fill, bar, timeline, poll, result, actions};
}

function startRunTimer(card) {
  clearRunTimer(card);
  const tick = () => {
    if (!card._ui || !card._ui.timer || card._terminal) return;
    const seconds = Math.max(0, (Date.now() - card._startedAt) / 1000);
    card._ui.timer.textContent = `已用时 ${formatClock(seconds)}`;
  };
  tick();
  card._timerId = setInterval(tick, 1000);
}

function processRunEvent(card, run, event, index) {
  if (!event || typeof event !== 'object') return;
  let key;
  if (event.event_id !== undefined && event.event_id !== null) key = `id:${event.event_id}`;
  else key = `idx:${index}:${safeJson(event).slice(0, 80)}`;
  if (card._seenEvents.has(key)) return;
  card._seenEvents.add(key);
  const type = event.type;
  if (type === 'memory') {
    const keys = Array.isArray(event.keys) ? event.keys : [];
    const row = el('div', 'disclosure-row');
    row.append(el('span', 'disclosure-tag', '记忆'));
    row.append(el('span', '', `已载入 ${keys.length ? keys.join('、') : '无'} · 历史 ${Number(event.history_count) || 0} 条`));
    card._ui.timeline.append(row);
  } else if (type === 'disclosure') {
    const row = el('div', 'disclosure-row');
    const level = event.level || 'L1';
    row.dataset.level = level;
    row.append(el('span', 'disclosure-tag', level));
    if (level === 'L1') {
      const count = Array.isArray(event.catalog) ? event.catalog.length : 0;
      row.append(el('span', '', `目录披露：${count} 个 Skill`));
    } else if (level === 'L2') {
      const skill = skillName(event.skill_id || '');
      row.append(el('span', '', `指令披露：${skill}${event.round ? ` · 第 ${event.round} 轮` : ''}`));
    } else {
      const skill = skillName(event.skill_id || '');
      row.append(el('span', '', `接口与 Schema 披露：${skill}`));
    }
    card._ui.timeline.append(row);
  } else if (type === 'stage') {
    updateStageRow(card, event);
  } else if (type === 'error') {
    card._errorEvent = event.message || '运行失败';
  } else if (type === 'done') {
    card._doneEvent = true;
  }
}

function updateStageRow(card, event) {
  const round = Number(event.round) || 0;
  const rowKey = event.index !== undefined && event.index !== null
    ? `index:${event.index}`
    : `round:${round}:${event.skill_id || 'skill'}`;
  let entry = card._stageRows.get(rowKey);
  if (!entry) {
    const row = el('div', 'stage-call');
    row.dataset.stageKey = rowKey;
    entry = {row, data: {}};
    card._stageRows.set(rowKey, entry);
    card._ui.timeline.append(row);
  }
  Object.assign(entry.data, event, {round});
  const status = event.status || 'running';
  let stateClass = 'running';
  let statusLabel = '执行中';
  if (status === 'running') {
    stateClass = 'running';
    statusLabel = event.background_status === 'ready' ? '后台已返回 · 继续执行' : '执行中';
  } else if (status === 'failed') {
    stateClass = 'failed';
    statusLabel = '失败';
  } else if (status === 'suspended') {
    const bg = event.background_status;
    if (bg === 'running') {
      stateClass = 'background';
      statusLabel = '后台运行中';
    } else if (bg === 'ready') {
      stateClass = 'background';
      statusLabel = '后台已返回';
    } else if (bg === 'interrupted') {
      stateClass = 'suspended';
      statusLabel = '超时挂起 · 后台已中断';
    } else {
      stateClass = 'suspended';
      statusLabel = '超时挂起';
    }
  } else if (status === 'cancelled') {
    stateClass = 'cancelled';
    statusLabel = '已取消';
  } else {
    const info = stageResultState(event.result);
    stateClass = info.stateClass;
    statusLabel = info.label;
  }
  entry.data.stateClass = stateClass;
  entry.data.statusLabel = statusLabel;
  entry.row.className = `stage-call ${stateClass}`;
  entry.row.dataset.status = stateClass;
  entry.row.replaceChildren();

  const dot = el('span', 'stage-dot');
  dot.setAttribute('aria-hidden', 'true');
  const main = el('div', 'stage-main');
  const line = el('div', 'stage-line');
  line.append(el('span', 'stage-title', event.title || skillName(event.skill_id || '') || event.skill_id || '步骤'));
  if (event.round) line.append(el('span', 'stage-round', `第 ${event.round} 轮`));
  if (event.index !== undefined && event.index !== null) {
    line.append(el('span', 'stage-index', event.total ? `步骤 ${event.index}/${event.total}` : `步骤 ${event.index}`));
  }
  line.append(el('span', `stage-status ${stateClass}`, statusLabel));
  if (event.duration_ms !== undefined && event.duration_ms !== null) {
    line.append(el('span', 'stage-duration', formatDurationMs(event.duration_ms)));
  }
  main.append(line);
  if (event.note) {
    const note = el('div', 'stage-note markdown-body');
    note.innerHTML = renderMarkdown(event.note);
    main.append(note);
  }
  if (status !== 'running' && event.result !== undefined && event.result !== null) {
    const details = el('details', 'raw-result');
    details.append(el('summary', '', '查看 Skill 返回结果'));
    const pre = el('pre', 'code-block');
    const code = document.createElement('code');
    code.textContent = safeJson(event.result);
    pre.append(code);
    details.append(pre);
    main.append(details);
  }
  entry.row.append(dot, main);
}

function updateRunProgress(card) {
  const ui = card._ui;
  const run = card._run || {};
  if (!ui) return {label: '准备中…', completed: 0, total: 0, current: 0};
  let total = 0;
  for (const entry of card._stageRows.values()) {
    const value = Number(entry.data && entry.data.total);
    if (Number.isFinite(value) && value > total) total = value;
  }
  if (!total) {
    const steps = Array.isArray(run.input && run.input.steps) ? run.input.steps.length : 0;
    const rounds = Number(run.input && run.input.rounds) || 1;
    total = steps ? steps * rounds : 0;
  }
  let completed = 0;
  let runningEntry = null;
  for (const entry of card._stageRows.values()) {
    const data = entry.data || {};
    if (data.stateClass === 'running' || data.status === 'running') runningEntry = entry;
    else if (data.stateClass === 'done' || data.stateClass === 'skipped') completed++;
  }
  const terminal = isSettledRunStatus(run.status);
  const bg = run.status === 'suspended' ? backgroundStatus(run) : null;
  let label = '准备中…';
  let current = completed;
  if (terminal) {
    if (run.status === 'completed') {
      label = `已完成 ${completed}${total ? `/${total}` : ''} 步`;
      current = total || completed;
    } else if (run.status === 'cancelled') {
      label = `已取消（完成 ${completed}${total ? `/${total}` : ''} 步）`;
    } else if (run.status === 'suspended') {
      if (bg === 'running') label = `后台运行中（已完成 ${completed}${total ? `/${total}` : ''} 步）`;
      else if (bg === 'ready') label = `后台已返回，等待继续（已完成 ${completed}${total ? `/${total}` : ''} 步）`;
      else if (bg === 'interrupted') label = `已挂起 · 后台已中断（已完成 ${completed}${total ? `/${total}` : ''} 步）`;
      else label = `已挂起（已完成 ${completed}${total ? `/${total}` : ''} 步）`;
    } else {
      label = `执行失败（完成 ${completed}${total ? `/${total}` : ''} 步）`;
    }
  } else if (runningEntry) {
    const data = runningEntry.data || {};
    const index = Number(data.index) || completed + 1;
    current = total ? Math.min(total, Math.max(index, completed)) : index;
    label = `正在执行第 ${data.index || completed + 1}${total ? `/${total}` : ''} 步 · ${data.title || skillName(data.skill_id || '') || '步骤'}`;
  } else if (completed > 0) {
    label = `已完成 ${completed}${total ? `/${total}` : ''} 步`;
  }
  ui.progressLabel.textContent = label;
  if (total) ui.fill.style.width = `${Math.min(100, Math.round((current / total) * 100))}%`;
  else ui.fill.style.width = terminal && run.status === 'completed' ? '100%' : '0%';

  const sid = card.dataset.sessionId;
  if (!terminal && state.sid === sid) {
    const activity = state.activities.get(sid);
    if (activity && activity.kind === 'running') {
      activity.progressLabel = label;
      setHint(`执行中 · ${label}`);
      if (activity.runId === card.dataset.runId) {
        showBanner('running', `当前会话正在执行（${label}），完成后可继续提问`);
      }
    }
  }
  return {label, completed, total, current};
}

function buildRunCard(run, sid) {
  const status = run.status || 'running';
  const card = el('article', `run-card ${status}`);
  card.dataset.runId = run.id;
  card.dataset.sessionId = sid || run.session_id || state.sid || '';
  card._run = run;
  card._stageRows = new Map();
  card._seenEvents = new Set();
  card._terminal = false;
  card._startedAt = (parseDate(run.created) || new Date()).getTime();
  initRunShell(card);
  const events = Array.isArray(run.events) ? run.events : [];
  events.forEach((event, index) => processRunEvent(card, run, event, index));
  updateRunProgress(card);
  if (isSettledRunStatus(status)) {
    finalizeRunCard(card, run, {restored: true});
  } else {
    startRunTimer(card);
  }
  return card;
}

function syncBackgroundCard(card, run) {
  if (!card || !card._ui || !run || run.status !== 'suspended') return;
  const bg = backgroundStatus(run);
  card.classList.toggle('background', bg === 'running' || bg === 'ready');
  card._ui.state.textContent = runStateText('suspended', run);
  updateRunProgress(card);
  renderRunResult(card, run);
}

function addWarningCallouts(host, warnings) {
  const items = Array.isArray(warnings) ? warnings.filter(Boolean) : [];
  if (!items.length) return;
  const callout = el('div', 'callout warn');
  callout.append(el('strong', 'callout-title', '模型提示'));
  const list = el('ul');
  items.forEach(item => list.append(el('li', '', String(item))));
  callout.append(list);
  host.append(callout);
}

function buildPerformanceSummary(result) {
  const data = result && result.data;
  if (!data) return null;
  const section = el('section', 'prediction-summary');
  section.append(el('h4', '', '性能预测结果'));
  if (result.status === 'ok' && data.pred) {
    const grid = el('dl', 'prediction-grid');
    const entries = [
      ['抗拉强度', 'UTS', 'MPa'],
      ['屈服强度', 'YS', 'MPa'],
      ['伸长率', 'EL', '%']
    ];
    for (const [label, key, unit] of entries) {
      if (data.pred[key] === undefined || data.pred[key] === null) continue;
      const item = el('div', 'prediction-item');
      item.append(el('dt', '', label));
      const dd = el('dd');
      dd.append(el('strong', 'prediction-value', formatNumber(data.pred[key], 2)));
      dd.append(el('span', 'unit', ` ${(data.units && data.units[key]) || unit}`));
      item.append(dd);
      grid.append(item);
    }
    if (grid.childElementCount) section.append(grid);
    if (data.experiment_verified === false) {
      const callout = el('div', 'callout warn');
      callout.append(el('strong', 'callout-title', '模型预测，未经实验验证'));
      callout.append(el('p', '', '以上结果来自模型推断，不能替代同工艺、同标距的拉伸试验复核。'));
      section.append(callout);
    }
    if (data.comparison && typeof data.comparison === 'object') {
      const labels = {UTS: '抗拉强度', YS: '屈服强度', EL: '伸长率'};
      const lines = [];
      for (const key of ['UTS', 'YS', 'EL']) {
        const cmp = data.comparison[key];
        if (!cmp) continue;
        const label = labels[key];
        const threshold = formatNumber(cmp.threshold);
        const margin = Number(cmp.margin);
        if (cmp.above === true) {
          lines.push(`${label}：高于目标 ${threshold}${Number.isFinite(margin) ? `，余量 ${formatNumber(margin)}` : ''}`);
        } else if (cmp.above === false) {
          lines.push(`${label}：低于目标 ${threshold}${Number.isFinite(margin) ? `，差距 ${formatNumber(Math.abs(margin))}` : ''}`);
        } else {
          lines.push(`${label}：目标 ${threshold}`);
        }
      }
      if (lines.length) {
        const list = el('ul', 'comparison-list');
        lines.forEach(line => list.append(el('li', '', line)));
        section.append(list);
      }
    }
    const warnings = Array.isArray(result.warnings) ? result.warnings.slice() : [];
    if (Array.isArray(data.warnings)) data.warnings.forEach(item => {
      if (!warnings.includes(item)) warnings.push(item);
    });
    addWarningCallouts(section, warnings);
    const support = data.support;
    const supportText = typeof support === 'string' || typeof support === 'number' ? ` · 支撑度：${support}` : '';
    if (data.version) section.append(el('p', 'muted prediction-version', `模型版本：${data.version}${supportText}`));
    return section;
  }
  if (result.status === 'needs_input') {
    const warnings = Array.isArray(result.warnings) ? result.warnings.filter(Boolean) : [];
    if (warnings.length) {
      const callout = el('div', 'callout warn');
      callout.append(el('strong', 'callout-title', '需要补充输入'));
      const list = el('ul');
      warnings.forEach(item => list.append(el('li', '', String(item))));
      callout.append(list);
      section.append(callout);
    } else {
      section.append(el('p', 'muted', '需要补充确定的成分与工艺参数后才能进行性能预测。'));
    }
    return section;
  }
  return null;
}

function renderRunResult(card, run) {
  const host = card._ui && card._ui.result;
  if (!host) return;
  host.replaceChildren();
  const status = run.status || '';
  const errorMessage = run.error || card._errorEvent || '';
  if (errorMessage && status !== 'completed') {
    const title = status === 'cancelled'
      ? '已停止执行'
      : status === 'suspended' ? runStateText('suspended', run) : '执行失败';
    const callout = el('div', `callout ${status === 'failed' || !status ? 'danger' : 'warn'}`);
    callout.setAttribute('role', 'alert');
    callout.append(el('strong', 'callout-title', title));
    if (String(errorMessage) !== title) callout.append(el('p', '', String(errorMessage)));
    host.append(callout);
  }
  const result = run.result;
  if (result && typeof result === 'object') {
    if (result.conclusion) {
      const conclusion = el('div', 'run-conclusion markdown-body');
      conclusion.innerHTML = renderMarkdown(result.conclusion);
      host.append(conclusion);
    }
    const outputs = Array.isArray(result.outputs) ? result.outputs : [];
    let hasPerformance = false;
    for (const output of outputs) {
      if (!output || output.skill_id !== 'performance') continue;
      const block = buildPerformanceSummary(output.result);
      if (block) {
        host.append(block);
        hasPerformance = true;
      }
    }
    if (!hasPerformance) {
      const warnings = [];
      outputs.forEach(output => {
        const list = output && output.result && Array.isArray(output.result.warnings) ? output.result.warnings : [];
        list.forEach(item => {
          if (item && !warnings.includes(item)) warnings.push(item);
        });
      });
      addWarningCallouts(host, warnings);
    }
    if (Array.isArray(result.next_steps) && result.next_steps.length) {
      const section = el('section', 'next-steps');
      section.append(el('h4', '', '下一步建议'));
      const list = el('ul');
      result.next_steps.forEach(step => list.append(el('li', '', String(step))));
      section.append(list);
      host.append(section);
    }
    const meta = el('div', 'run-meta');
    if (result.requirements && result.requirements.scenario) {
      meta.append(el('span', 'tag', `场景：${result.requirements.scenario}`));
    }
    if (result.mode) meta.append(el('span', 'tag', `模式：${result.mode}`));
    if (result.duration_ms !== undefined && result.duration_ms !== null) {
      meta.append(el('span', 'tag', `耗时：${formatDurationMs(result.duration_ms) || `${Math.round(result.duration_ms)} ms`}`));
    }
    if (meta.childElementCount) host.append(meta);
    const details = el('details', 'raw-result');
    details.append(el('summary', '', '查看完整结果 JSON'));
    const pre = el('pre', 'code-block');
    const code = document.createElement('code');
    code.textContent = safeJson(result);
    pre.append(code);
    details.append(pre);
    host.append(details);
  }
  renderRunActions(card, run);
}

function renderRunActions(card, run) {
  const host = card._ui && card._ui.actions;
  if (!host) return;
  host.replaceChildren();
  const status = run.status || '';
  if (status === 'suspended') {
    const bg = backgroundStatus(run);
    const resume = el('button', 'primary resume-run-btn', bg === 'running' ? '立即重试此步骤' : '恢复执行');
    resume.type = 'button';
    resume.title = bg === 'running' ? '取消后台任务并重新执行超时的步骤' : '重新执行超时的步骤';
    resume.addEventListener('click', () => resumeSuspendedRun(card, resume, run, 'retry'));
    const skip = el('button', 'secondary skip-run-btn', '跳过此步骤');
    skip.type = 'button';
    skip.title = bg === 'running' ? '取消后台任务并跳过超时的步骤' : '跳过超时的步骤，继续剩余步骤';
    skip.addEventListener('click', () => resumeSuspendedRun(card, skip, run, 'skip'));
    const stop = el('button', 'ghost stop-run-btn', '停止任务');
    stop.type = 'button';
    stop.addEventListener('click', () => cancelSuspendedRun(card, stop, run));
    host.append(resume, skip, stop);
  } else if (status === 'failed' || status === 'cancelled') {
    const retry = el('button', 'secondary retry-run-btn', '重试此任务');
    retry.type = 'button';
    retry.addEventListener('click', () => retryRun(card, retry, run));
    host.append(retry);
    if (run.input && run.input.message) {
      const replanButton = el('button', 'ghost', '重新规划');
      replanButton.type = 'button';
      replanButton.addEventListener('click', () => replanFromRun(run, replanButton));
      host.append(replanButton);
    }
    if (isModelError({message: run.error || card._errorEvent || ''})) {
      const modelButton = el('button', 'ghost', '模型设置');
      modelButton.type = 'button';
      modelButton.addEventListener('click', () => openModelSettings(modelButton));
      host.append(modelButton);
    }
  } else if (status === 'completed') {
    if (run.result && run.result.conclusion) {
      const copyButton = el('button', 'ghost', '复制结论');
      copyButton.type = 'button';
      copyButton.addEventListener('click', () => copyText(run.result.conclusion, '已复制结论'));
      host.append(copyButton);
    }
    const continueButton = el('button', 'ghost', '继续提问');
    continueButton.type = 'button';
    continueButton.addEventListener('click', () => {
      const prompt = $('#prompt');
      if (prompt && !prompt.disabled) {
        prompt.focus();
        showToast('请在输入框中补充下一步问题');
      }
    });
    host.append(continueButton);
  }
  host.hidden = !host.childElementCount;
}

function finalizeRunCard(card, run, opts = {}) {
  if (card._terminal) return;
  card._terminal = true;
  clearRunTimer(card);
  const status = run.status || 'failed';
  card.classList.remove('running', 'completed', 'failed', 'cancelled', 'suspended', 'background');
  card.classList.add(status);
  const bg = status === 'suspended' ? backgroundStatus(run) : null;
  if (bg === 'running' || bg === 'ready') card.classList.add('background');
  if (card._ui) {
    card._ui.state.textContent = runStateText(status, run);
    if (card._ui.poll) {
      card._ui.poll.hidden = true;
      card._ui.poll.replaceChildren();
    }
  }
  updateRunProgress(card);
  const resultDuration = run.result && Number(run.result.duration_ms);
  const durationMs = Number.isFinite(resultDuration) && resultDuration >= 0
    ? resultDuration
    : Math.max(0, Date.now() - card._startedAt);
  if (card._ui && card._ui.timer) {
    card._ui.timer.textContent = durationMs ? `总用时 ${formatClock(durationMs / 1000)}` : '已结束';
  }
  renderRunResult(card, run);
  const sid = card.dataset.sessionId || run.session_id;
  const activity = state.activities.get(sid);
  if (activity && activity.runId === run.id) state.activities.delete(sid);
  if (state.sid === sid) {
    clearBanner('running');
    syncComposerState();
    updateChatHeader();
    if (status === 'completed') {
      clearBanner('suspended');
      setHint('空闲 · 可继续提问');
    } else if (status === 'cancelled') {
      clearBanner('suspended');
      setHint('已取消');
    } else if (status === 'suspended') {
      showBanner('suspended', suspendedBannerText(run));
      setHint(suspendedHintText(run));
    } else {
      clearBanner('suspended');
      setHint('执行失败 · 可重试');
    }
  } else {
    renderSessions();
    updateChatHeader();
  }
  if (!opts.restored) {
    loadSessions({quiet: true});
    if (status === 'completed') {
      const conclusion = run.result && run.result.conclusion;
      announce(conclusion ? `执行完成：${String(conclusion).slice(0, 120)}` : '工作流执行完成');
    } else if (status === 'cancelled') {
      announce('任务已停止');
    } else if (status === 'suspended') {
      if (bg === 'running') {
        announce('Skill 超时，已转入后台继续运行，返回结果后会自动继续剩余步骤');
        showToast('Skill 超时，已转入后台继续运行');
      } else if (bg === 'ready') {
        announce('后台 Skill 已返回结果，当前会话空闲后会自动继续剩余步骤');
        showToast('后台 Skill 已返回结果，等待自动继续');
      } else if (bg === 'interrupted') {
        announce('任务已挂起，后台任务已中断，可恢复执行或跳过此步骤');
        showToast('任务已挂起，后台任务已中断');
      } else {
        announce('任务已自动挂起，可继续提问，稍后恢复执行或跳过此步骤');
        showToast('任务已自动挂起，可继续提问');
      }
    } else {
      announce(`执行失败：${run.error || '请查看运行详情'}`);
      showToast(`执行失败：${run.error || '请查看运行详情'}`);
    }
  }
}

function reactivateRunCard(card, run, label) {
  card._terminal = false;
  card._errorEvent = '';
  card._doneEvent = false;
  const duration = run.result && Number(run.result.duration_ms);
  card._startedAt = Date.now() - (Number.isFinite(duration) && duration >= 0 ? duration : 0);
  card._run = {...(card._run || run), ...run, status: 'running', error: null, result: null};
  card.classList.remove('completed', 'failed', 'cancelled', 'suspended', 'background');
  card.classList.add('running');
  if (card._ui) {
    card._ui.state.textContent = runStateText('running');
    card._ui.result.replaceChildren();
    card._ui.actions.replaceChildren();
    card._ui.actions.hidden = true;
    hidePollStatus(card);
    card._ui.progressLabel.textContent = label;
  }
  startRunTimer(card);
  updateRunProgress(card);
}

async function resumeSuspendedRun(card, button, run, action) {
  const sid = card.dataset.sessionId || run.session_id || state.sid;
  const runId = run.id || card.dataset.runId;
  if (!runId || !sid) {
    showToast('缺少任务信息，无法恢复');
    return;
  }
  if (button.disabled) return;
  if (isSessionBusy(sid)) {
    showToast('当前会话已有任务运行，请等待完成或先停止');
    return;
  }
  const buttons = $$('.run-actions button', card);
  buttons.forEach(item => { item.disabled = true; });
  const originalLabel = button.textContent;
  const busyLabel = action === 'skip' ? '正在跳过…' : '正在恢复…';
  button.textContent = busyLabel;
  const progressLabel = action === 'skip' ? '跳过挂起步骤…' : '恢复执行中…';
  try {
    await api(`/api/runs/${encodeURIComponent(runId)}/resume`, {action}, {timeout: 30000});
    state.activities.set(sid, {kind: 'running', runId, progressLabel});
    reactivateRunCard(card, run, progressLabel);
    startRunPoll(runId, sid, card);
    if (state.sid === sid) {
      clearBanner('suspended');
      syncComposerState();
      setHint(`执行中 · ${progressLabel}`);
      updateChatHeader();
    }
    loadSessions({quiet: true});
    announce(action === 'skip' ? '已跳过挂起步骤，继续执行剩余步骤' : '已恢复执行挂起任务');
  } catch (error) {
    buttons.forEach(item => { item.disabled = false; });
    button.textContent = originalLabel;
    showToast(`恢复失败：${error.message}`);
    if (error.status === 409 || error.status === 404) {
      try {
        const latest = await api(`/api/runs/${encodeURIComponent(runId)}`, undefined, {timeout: 15000});
        applyRunUpdate(card, latest);
        if (isRunSettled(latest) && !card._terminal) finalizeRunCard(card, latest, {restored: true});
      } catch {
        // keep the suspended card as-is when the refresh also fails
      }
    }
  }
}

async function cancelSuspendedRun(card, button, run) {
  const sid = card.dataset.sessionId || run.session_id || state.sid;
  const runId = run.id || card.dataset.runId;
  if (!runId || button.disabled) return;
  const buttons = $$('.run-actions button', card);
  buttons.forEach(item => { item.disabled = true; });
  const originalLabel = button.textContent;
  button.textContent = '正在停止…';
  try {
    await api(`/api/runs/${encodeURIComponent(runId)}/cancel`, {method: 'POST'}, {timeout: 15000});
    const updated = await api(`/api/runs/${encodeURIComponent(runId)}`, undefined, {timeout: 15000});
    card._terminal = false;
    applyRunUpdate(card, updated);
    finalizeRunCard(card, updated);
    if (state.sid === sid) syncComposerState();
  } catch (error) {
    buttons.forEach(item => { item.disabled = false; });
    button.textContent = originalLabel;
    showToast(`停止失败：${error.message}`);
  }
}

function applyRunUpdate(card, run) {
  card._run = run;
  const events = Array.isArray(run.events) ? run.events : [];
  events.forEach((event, index) => processRunEvent(card, run, event, index));
  updateRunProgress(card);
  if (run.status === 'suspended' && card._terminal) syncBackgroundCard(card, run);
}

function pollerKey(sid, runId) {
  return `${sid}:${runId}`;
}

function stopPoller(sid, runId) {
  const stopOne = key => {
    const poller = state.pollers.get(key);
    if (!poller) return;
    poller.stopped = true;
    if (poller.timer) clearTimeout(poller.timer);
    if (poller.controller) poller.controller.abort();
    if (poller.card && !poller.card._terminal) clearRunTimer(poller.card);
    state.pollers.delete(key);
  };
  if (sid && runId) {
    stopOne(pollerKey(sid, runId));
    return;
  }
  if (!sid) {
    Array.from(state.pollers.keys()).forEach(stopOne);
    return;
  }
  Array.from(state.pollers.keys()).forEach(key => {
    const poller = state.pollers.get(key);
    if (poller && poller.sid === sid) stopOne(key);
  });
}

function stopAllPollers() {
  stopPoller(null);
}

function hidePollStatus(card) {
  const poll = card && card._ui && card._ui.poll;
  if (!poll) return;
  poll.hidden = true;
  poll.replaceChildren();
}

function showPollStatus(card, text, withReconnect) {
  const poll = card && card._ui && card._ui.poll;
  if (!poll) return;
  poll.hidden = false;
  poll.replaceChildren(el('span', 'poll-status-text', text));
  if (withReconnect) {
    const button = el('button', 'message-action', '重新连接');
    button.type = 'button';
    button.addEventListener('click', () => {
      hidePollStatus(card);
      const sid = card.dataset.sessionId;
      const runId = card.dataset.runId;
      if (!sid || !runId) return;
      const activity = state.activities.get(sid);
      if (!activity || activity.runId !== runId) {
        state.activities.set(sid, {kind: 'running', runId, progressLabel: card._ui.progressLabel.textContent || '执行中…'});
        if (state.sid === sid) {
          syncComposerState();
          updateChatHeader();
        }
        renderSessions();
      }
      if (state.sid === sid) setHint('执行中 · 正在重新连接进度…');
      startRunPoll(runId, sid, card);
    });
    poll.append(button);
  }
}

function startRunPoll(runId, sid, card) {
  if (!runId || !sid || !card) return;
  const key = pollerKey(sid, runId);
  const existing = state.pollers.get(key);
  if (existing) {
    existing.stopped = true;
    if (existing.timer) clearTimeout(existing.timer);
    if (existing.controller) existing.controller.abort();
    if (existing.card && existing.card !== card && !existing.card._terminal) clearRunTimer(existing.card);
    state.pollers.delete(key);
  }
  const poller = {key, runId, sid, card, stopped: false, controller: null, timer: null, failures: 0, pollCount: 0};
  state.pollers.set(key, poller);
  pollRunOnce(poller);
}

async function pollRunOnce(poller) {
  if (poller.stopped) return;
  const controller = new AbortController();
  poller.controller = controller;
  try {
    const run = await api(`/api/runs/${encodeURIComponent(poller.runId)}`, undefined, {
      signal: controller.signal,
      timeout: 15000
    });
    if (poller.stopped) return;
    poller.failures = 0;
    poller.pollCount++;
    hidePollStatus(poller.card);
    if (poller.card.isConnected || poller.card._terminal === false) {
      applyRunUpdate(poller.card, run);
    }
    if (isRunSettled(run)) {
      finalizeRunCard(poller.card, run);
      if (state.pollers.get(poller.key) === poller) state.pollers.delete(poller.key);
      poller.stopped = true;
      return;
    }
    if (run.status === 'suspended') {
      // 后台 Skill 仍在运行或已返回等待自动继续：保持轮询，直到任务恢复或结束。
      const delay = poller.pollCount <= 2 ? 700 : 1500;
      poller.timer = setTimeout(() => pollRunOnce(poller), delay);
      return;
    }
    if (!state.activities.has(poller.sid)) {
      const label = poller.card._ui && poller.card._ui.progressLabel
        ? poller.card._ui.progressLabel.textContent : '执行中…';
      state.activities.set(poller.sid, {kind: 'running', runId: poller.runId, progressLabel: label});
      if (state.sid === poller.sid) {
        syncComposerState();
        updateChatHeader();
      } else {
        renderSessions();
      }
    }
    const delay = poller.pollCount <= 2 ? 700 : 1200;
    poller.timer = setTimeout(() => pollRunOnce(poller), delay);
  } catch (error) {
    if (poller.stopped || (error && error.name === 'AbortError')) return;
    poller.failures++;
    if (poller.failures >= POLL_MAX_FAILURES) {
      showPollStatus(poller.card, `连接中断，已重试 ${poller.failures} 次仍未恢复。请检查网络后重新连接。`, true);
      poller.stopped = true;
      if (state.pollers.get(poller.key) === poller) state.pollers.delete(poller.key);
      if (state.sid === poller.sid) {
        setHint('执行中 · 进度连接中断');
        announce('执行进度连接中断，请检查网络后点击重新连接');
      }
      return;
    }
    const delay = Math.min(5000, 600 * Math.pow(2, poller.failures - 1));
    showPollStatus(poller.card, `连接中断，正在重试…（第 ${poller.failures} 次，${Math.max(1, Math.round(delay / 1000))} 秒后）`, false);
    if (state.sid === poller.sid) setHint('执行中 · 连接中断，正在重试');
    poller.timer = setTimeout(() => pollRunOnce(poller), delay);
  }
}

async function retryRun(card, button, run) {
  const sid = state.sid;
  if (!sid || isSessionBusy(sid)) {
    showToast('当前会话已有任务运行，请等待完成或先停止');
    return;
  }
  if (button.disabled) return;
  const runId = run.id || card.dataset.runId;
  if (!runId) {
    showToast('缺少任务编号，无法重试');
    return;
  }
  const originalLabel = button.textContent;
  button.disabled = true;
  button.textContent = '正在重试…';
  try {
    const res = await api(`/api/runs/${encodeURIComponent(runId)}/retry`, {method: 'POST'}, {timeout: 30000});
    const newId = res && res.id;
    if (!newId) throw new Error('服务未返回新任务编号');
    state.activities.set(sid, {kind: 'running', runId: newId, progressLabel: '准备中…'});
    syncComposerState();
    updateChatHeader();
    const initialRun = {
      id: newId,
      session_id: sid,
      status: 'running',
      input: run.input || {},
      result: null,
      error: null,
      created: new Date().toISOString(),
      events: []
    };
    const pinnedBefore = isNearBottom();
    const newCard = buildRunCard(initialRun, sid);
    const box = messagesBox();
    if (box) box.append(newCard);
    afterContentChange(pinnedBefore, false);
    startRunPoll(newId, sid, newCard);
    setHint('执行中 · 准备中…');
    announce('已重新开始任务');
    showToast('已重新开始任务');
    button.textContent = '已重试';
    loadSessions({quiet: true});
  } catch (error) {
    button.disabled = false;
    button.textContent = originalLabel;
    setHint('执行失败 · 可重试');
    announce(`重试失败：${error.message}`);
    showToast(`重试失败：${error.message}`);
  }
}

async function replanFromRun(run, button) {
  const request = run.input || {};
  const message = request.message || '';
  if (!message) {
    showToast('缺少原始任务描述，无法重新规划');
    return;
  }
  const sid = state.sid;
  if (!sid || isSessionBusy(sid)) {
    showToast('当前会话已有任务进行中，请等待完成或先停止');
    return;
  }
  if (button.disabled) return;
  const controller = new AbortController();
  state.activities.set(sid, {kind: 'planning', action: 'replan', controller});
  button.disabled = true;
  button.textContent = '正在重新规划…';
  syncComposerState();
  updateChatHeader();
  setHint('正在重新规划…');
  announce('正在重新规划候选方案');
  const payload = {session_id: sid, message, rounds: Number(request.rounds) || 2, silent: true};
  if (request.scenario) payload.scenario = request.scenario;
  if (request.goals) payload.goals = request.goals;
  try {
    const data = await api('/api/plans', payload, {signal: controller.signal, timeout: 95000});
    if (state.sid === sid) {
      const pinnedBefore = isNearBottom();
      renderPlanResult(data, sid, {pinnedBefore});
      loadSessions({quiet: true});
      setHint(data && data.kind === 'workflow' ? '已生成候选方案' : '已回复');
      announce(data && data.kind === 'workflow' ? '已重新生成候选方案' : '已重新规划并回复');
    }
  } catch (error) {
    if (state.sid === sid) {
      if (error.name === 'AbortError') {
        setHint('已取消');
        announce('已取消重新规划');
      } else {
        appendErrorMessage(`重新规划失败：${error.message}`, {
          openModel: isModelError(error),
          retry: () => replanFromRun(run, button)
        });
        setHint('执行失败 · 可重试');
        announce(`重新规划失败：${error.message}`);
      }
    }
  } finally {
    if (state.activities.get(sid) && state.activities.get(sid).controller === controller) {
      state.activities.delete(sid);
    }
    button.disabled = false;
    button.textContent = '重新规划';
    syncComposerState();
    updateChatHeader();
  }
}

function renderWelcome() {
  const box = messagesBox();
  if (!box) return;
  removeWelcome();
  const wrap = el('section', 'welcome');
  wrap.append(el('h2', 'welcome-title', '从一个材料设计任务开始'));
  wrap.append(el('p', 'welcome-lead', '用自然语言描述目标、场景与约束，智能体会先给出候选工作流，确认后再执行。'));
  const steps = el('ol', 'welcome-tips');
  [
    ['描述任务', '说明材料、场景与目标指标，例如强度、轻量化或工艺约束。'],
    ['确认方案', '比较候选工作流与能力边界，选择其一确认执行。'],
    ['查看结果', '追踪每一步执行进度，阅读结论与下一步建议，必要时重试或重新规划。']
  ].forEach(([title, desc]) => {
    const item = el('li');
    item.append(el('strong', '', title), el('span', '', ` ${desc}`));
    steps.append(item);
  });
  wrap.append(steps);
  const boundary = el('div', 'welcome-boundary');
  boundary.append(el('strong', '', '能力边界'));
  boundary.append(el('p', '', '已就绪：文献检索、性能预测、知识图谱、数据库查询；待实现：需求分析、成分设计、组织与相、制备工艺、多目标决策。涉及待实现 Skill 的方案会先给出占位结果与能力提示，不会伪造预测数据。'));
  wrap.append(boundary);
  wrap.append(el('p', 'muted welcome-foot', '也可以直接点击下方示例任务快速开始。'));
  box.append(wrap);
}

function fallbackTimeline(data) {
  const items = [];
  (Array.isArray(data.messages) ? data.messages : []).forEach(message => items.push({type: 'message', ...message}));
  const plans = Array.isArray(data.all_plans) ? data.all_plans : Array.isArray(data.plans) ? data.plans : [];
  plans.forEach(plan => items.push({type: 'plan', ...plan}));
  (Array.isArray(data.runs) ? data.runs : []).forEach(run => items.push({type: 'run', ...run}));
  return items
    .map((item, index) => ({item, index, time: (parseDate(item.created) || new Date(0)).getTime()}))
    .sort((a, b) => (a.time - b.time) || (a.index - b.index))
    .map(entry => entry.item);
}

function renderTimelineItem(item, sid) {
  const box = messagesBox();
  if (!box || !item) return null;
  const type = item.type || (item.role ? 'message' : item.skill_id ? 'plan' : null);
  if (type === 'message' || item.role) {
    const role = item.role === 'user' ? 'user' : 'assistant';
    const content = item.content || '';
    if (!String(content).trim()) return null;
    appendMessage(role, content, {
      time: item.created,
      allowEdit: role === 'user',
      allowRegenerate: role === 'assistant'
    });
    return null;
  }
  if (type === 'plan') {
    const candidates = Array.isArray(item.candidates) ? item.candidates : [];
    const status = item.status || 'pending';
    if (status === 'dismissed' && !candidates.length && !item.reply) {
      const card = buildDismissedPlanCard(item);
      box.append(card);
      return null;
    }
    if (item.reply) {
      appendMessage('assistant', item.reply, {time: item.created, allowRegenerate: false});
    }
    let card;
    if (status === 'confirmed') {
      let chosen = item.chosen;
      if (!chosen && candidates.length) {
        const chosenId = item.chosen_id ?? item.chosen_candidate_id;
        chosen = candidates.find((candidate, index) => String(candidate.id ?? index + 1) === String(chosenId)) || candidates[0];
      }
      card = buildConfirmedPlanCard(item, chosen);
    } else if (status === 'dismissed') {
      card = buildDismissedPlanCard(item);
    } else {
      card = createPlanCard({...item, status: 'pending', chosen: null});
    }
    box.append(card);
    return null;
  }
  if (type === 'run') {
    const run = {...item, session_id: item.session_id || sid};
    if (!run.id) return null;
    const card = buildRunCard(run, sid);
    box.append(card);
    return card;
  }
  return null;
}

async function restoreSession(id) {
  const seq = ++state.restoreSeq;
  clearBanner('restore');
  clearBanner('running');
  clearBanner('suspended');
  let data;
  try {
    data = await api(`/api/sessions/${encodeURIComponent(id)}`, undefined, {timeout: 20000});
  } catch (error) {
    if (seq !== state.restoreSeq) return;
    if (error.status === 404) {
      state.sid = null;
      storeSid(null);
      state.sessionDetail = null;
      state.timeline = [];
      state.hasTimeline = false;
      state.activities.delete(id);
      stopPoller(id);
      clearMessagesDom();
      renderWelcome();
      setHint('空闲 · 可继续提问');
      updateChatHeader();
      syncComposerFromSession();
      renderSessions();
      announce('会话不存在或已被删除，已回到新对话');
      showToast('会话不存在或已被删除，已回到新对话');
      return;
    }
    showBanner('restore', `会话加载失败：${error.message}`, () => reloadCurrentSession());
    clearMessagesDom();
    renderWelcome();
    appendErrorMessage(`会话加载失败：${error.message}`, {retry: () => reloadCurrentSession()});
    setHint('会话加载失败 · 可重试');
    updateChatHeader();
    syncComposerFromSession();
    announce(`会话加载失败：${error.message}`);
    return;
  }
  if (seq !== state.restoreSeq) return;
  state.sessionDetail = data;
  state.timeline = Array.isArray(data.timeline) ? data.timeline : [];
  state.hasTimeline = Array.isArray(data.timeline);
  clearMessagesDom();
  const timeline = state.hasTimeline ? state.timeline : fallbackTimeline(data);
  let runningRun = null;
  let runningCard = null;
  let suspendedRun = null;
  let suspendedCard = null;
  for (const item of timeline) {
    const card = renderTimelineItem(item, id);
    if (item && item.type === 'run') {
      const status = item.status || 'running';
      if (status === 'suspended') {
        suspendedRun = item;
        suspendedCard = card;
        continue;
      }
      if (!isTerminalRunStatus(status) && card) {
        runningRun = item;
        runningCard = card;
      }
    }
  }
  if (runningRun && runningCard) {
    const label = (runningCard._ui && runningCard._ui.progressLabel.textContent) || '执行中…';
    state.activities.set(id, {kind: 'running', runId: runningRun.id, progressLabel: label});
  }
  const box = messagesBox();
  if (!box || !box.childElementCount) renderWelcome();
  else scrollToBottom();
  if (runningRun && runningCard) {
    const label = (runningCard._ui && runningCard._ui.progressLabel.textContent) || '执行中…';
    const activity = state.activities.get(id);
    if (activity && activity.runId === runningRun.id) activity.progressLabel = label;
    if (state.sid === id) {
      showBanner('running', `当前会话正在执行（${label}），完成后可继续提问`);
      setHint(`执行中 · ${label}`);
    }
    startRunPoll(runningRun.id, id, runningCard);
  } else if (suspendedRun && suspendedCard && isBackgroundActive(suspendedRun)) {
    if (state.sid === id) {
      showBanner('suspended', suspendedBannerText(suspendedRun));
      setHint(suspendedHintText(suspendedRun));
    }
    startRunPoll(suspendedRun.id, id, suspendedCard);
  } else if (state.sid === id) {
    if (suspendedRun) {
      showBanner('suspended', suspendedBannerText(suspendedRun));
      setHint(suspendedHintText(suspendedRun));
    } else {
      setHint('空闲 · 可继续提问');
    }
  }
  updateChatHeader();
  renderSessions();
  syncComposerFromSession();
}

function selectSession(id) {
  if (!id) return;
  closeSessionsDrawer(false);
  state.sid = id;
  storeSid(id);
  state.sessionDetail = null;
  state.timeline = [];
  state.hasTimeline = false;
  clearBanner('restore');
  clearMessagesDom();
  const box = messagesBox();
  if (box) box.append(el('p', 'messages-loading', '正在加载会话…'));
  updateChatHeader();
  renderSessions();
  syncComposerFromSession();
  restoreSession(id);
}

function reloadCurrentSession() {
  if (!state.sid) return;
  restoreSession(state.sid);
}

function updatePromptMeta() {
  const prompt = $('#prompt');
  if (!prompt) return;
  const value = prompt.value || '';
  const counter = $('#char-count');
  if (counter) counter.textContent = `${value.length}/${MAX_PROMPT}`;
  prompt.style.height = 'auto';
  const next = Math.min(Math.max(prompt.scrollHeight || 52, 52), 220);
  prompt.style.height = `${next}px`;
}

function saveCurrentDraft() {
  const prompt = $('#prompt');
  if (!prompt || prompt.disabled) return;
  writeDraft(state.sid, prompt.value);
}

function syncComposerFromSession() {
  const prompt = $('#prompt');
  if (!prompt) return;
  const activity = activityFor(state.sid);
  const preSessionSubmitting = state.submitting && state.sid === state.submittingSid;
  if (!activity && !preSessionSubmitting) {
    prompt.value = readDraft(state.sid) || '';
  } else if (state.sid) {
    prompt.value = '';
  }
  updatePromptMeta();
  syncComposerState();
}

function syncComposerState() {
  const prompt = $('#prompt');
  const send = $('#send');
  const stop = $('#stop-btn');
  const composer = $('#composer');
  if (!prompt || !send || !stop) return;
  const activity = activityFor(state.sid);
  const preSessionSubmitting = state.submitting && (!state.submittingSid || state.sid === state.submittingSid);
  const planning = preSessionSubmitting || !!(activity && activity.kind === 'planning');
  const running = !!(activity && activity.kind === 'running');
  const locked = planning || running;
  prompt.disabled = locked;
  send.disabled = locked;
  send.setAttribute('aria-busy', planning ? 'true' : 'false');
  const label = send.querySelector('.send-label');
  if (label) label.textContent = planning ? '生成中…' : '发送';
  const spinner = send.querySelector('.send-spinner');
  if (spinner) spinner.hidden = !planning;
  if (composer) composer.setAttribute('aria-busy', locked ? 'true' : 'false');
  stop.hidden = !locked;
  stop.disabled = false;
  stop.textContent = planning ? '停止生成' : '停止执行';
  $$('.chip-btn').forEach(chip => {
    chip.disabled = locked;
  });
  syncAllPlanButtons();
}

function readParams() {
  const scenario = ($('#scenario')?.value || '').trim();
  const definitions = [
    {key: 'tensile', selector: '#goal-tensile', label: '目标抗拉强度', max: 2000},
    {key: 'yield_strength', selector: '#goal-yield', label: '目标屈服强度', max: 2000},
    {key: 'elongation', selector: '#goal-elongation', label: '目标伸长率', max: 100}
  ];
  const values = {};
  let hasAny = false;
  for (const def of definitions) {
    const field = $(def.selector);
    const raw = (field?.value || '').trim();
    if (raw === '') {
      values[def.key] = undefined;
      continue;
    }
    const number = Number(raw);
    if (!Number.isFinite(number) || number <= 0 || number > def.max) {
      return {error: `${def.label}需要是 0 到 ${def.max} 之间的正数`, field};
    }
    values[def.key] = number;
    hasAny = true;
  }
  const payload = {};
  if (hasAny) {
    payload.goals = {
      tensile: values.tensile ?? DEFAULT_GOALS.tensile,
      yield_strength: values.yield_strength ?? DEFAULT_GOALS.yield_strength,
      elongation: values.elongation ?? DEFAULT_GOALS.elongation
    };
  }
  if (scenario) payload.scenario = scenario;
  return {payload};
}

function deriveSessionTitle(text) {
  const clean = String(text || '').replace(/\s+/g, ' ').trim();
  if (!clean) return '材料设计会话';
  return clean.length > 22 ? `${clean.slice(0, 22)}…` : clean;
}

async function stopCurrentActivity() {
  const activity = activityFor(state.sid);
  if (state.submitting && state.submittingController) {
    state.submittingController.abort();
    setHint('正在停止生成…');
    announce('正在停止生成');
    return;
  }
  if (!activity) return;
  if (activity.kind === 'planning') {
    if (activity.controller) activity.controller.abort();
    setHint('正在停止生成…');
    announce('正在停止生成');
    return;
  }
  if (activity.kind === 'running') {
    const stop = $('#stop-btn');
    if (stop) {
      stop.disabled = true;
      stop.textContent = '正在停止…';
    }
    try {
      await api(`/api/runs/${encodeURIComponent(activity.runId)}/cancel`, {method: 'POST'}, {timeout: 15000});
      setHint('正在停止执行…');
      announce('正在停止任务');
      showToast('正在停止任务…');
    } catch (error) {
      showToast(`停止失败：${error.message}`);
      announce(`停止失败：${error.message}`);
      syncComposerState();
    }
  }
}

function restorePromptIfEmpty(text) {
  const prompt = $('#prompt');
  if (!prompt) return;
  if (!prompt.value.trim()) {
    prompt.value = text;
    updatePromptMeta();
  }
  writeDraft(state.sid, text);
}

async function submitPrompt() {
  const prompt = $('#prompt');
  if (!prompt) return;
  const text = (prompt.value || '').trim();
  if (!text) {
    const form = $('#composer');
    if (form && typeof form.reportValidity === 'function') form.reportValidity();
    prompt.focus();
    return;
  }
  if (text.length > MAX_PROMPT) {
    showToast(`问题不能超过 ${MAX_PROMPT} 个字符`);
    prompt.focus();
    return;
  }
  const params = readParams();
  if (params.error) {
    showToast(params.error);
    params.field?.focus();
    return;
  }
  if (state.submitting) return;
  if (state.sid && isSessionBusy(state.sid)) {
    showToast('当前会话已有任务进行中，请等待完成或先停止');
    return;
  }
  const originalValue = prompt.value;
  const controller = new AbortController();
  let sid = state.sid;
  state.submitting = true;
  state.submittingSid = sid;
  state.submittingController = controller;
  setHint('正在理解任务…');
  announce('正在理解任务…');
  syncComposerState();
  let handled = false;
  try {
    if (!sid) {
      sid = await createSession(deriveSessionTitle(text));
      state.submittingSid = sid;
      if (controller.signal.aborted) throw abortError();
    }
    const userNode = appendMessage('user', text, {allowEdit: true});
    const pendingBubble = appendPendingAssistant('正在理解任务…');
    const activity = {kind: 'planning', action: 'submit', controller, sid};
    state.activities.set(sid, activity);
    state.submitting = false;
    if (state.submittingController === controller) state.submittingController = null;
    prompt.value = '';
    writeDraft(sid, '');
    updatePromptMeta();
    announce('正在理解任务…');
    setHint('正在理解任务…');
    updateChatHeader();
    renderSessions();
    syncComposerState();
    try {
      const data = await api('/api/plans', {session_id: sid, message: text, rounds: 2, ...params.payload}, {
        signal: controller.signal,
        timeout: 95000
      });
      handled = true;
      if (pendingBubble && pendingBubble.isConnected) pendingBubble.remove();
      if (state.sid === sid) {
        const pinnedBefore = isNearBottom();
        renderPlanResult(data, sid, {pinnedBefore});
        const hasWorkflow = data && data.kind === 'workflow' && Array.isArray(data.candidates) && data.candidates.length;
        setHint(hasWorkflow ? '已生成候选方案，请选择并确认执行' : '已回复');
        announce(hasWorkflow ? '已生成候选方案，请选择并确认执行' : '已收到回复');
      }
      loadSessions({quiet: true});
    } catch (error) {
      handled = true;
      if (pendingBubble && pendingBubble.isConnected) pendingBubble.remove();
      if (error && error.name === 'AbortError') {
        if (userNode && userNode.isConnected) userNode.remove();
        writeDraft(sid, originalValue);
        if (state.sid === sid) {
          restorePromptIfEmpty(originalValue);
          appendNotice('已取消生成，输入内容已恢复。');
          setHint('已取消');
          announce('已取消生成');
        } else {
          announce('后台会话已取消生成');
        }
      } else if (state.sid === sid) {
        const errorNode = appendErrorMessage(`请求失败：${error.message}`, {
          retry: () => retryPlanSubmit({sid, text, params, userNode, errorNode, originalValue}),
          edit: true,
          openModel: isModelError(error)
        });
        restorePromptIfEmpty(originalValue);
        setHint('执行失败 · 可重试');
        announce(`请求失败：${error.message}`);
      } else {
        writeDraft(sid, originalValue);
        announce(`后台会话请求失败：${error.message}`);
        showToast(`后台会话请求失败：${error.message}`);
      }
    } finally {
      if (state.activities.get(sid) && state.activities.get(sid).controller === controller) {
        state.activities.delete(sid);
      }
      updateChatHeader();
      renderSessions();
      syncComposerState();
    }
  } catch (outerError) {
    if (handled) return;
    if (outerError && outerError.name === 'AbortError') {
      setHint('已取消');
      announce('已取消生成');
      showToast('已取消生成');
    } else {
      const message = sid ? `请求失败：${outerError.message}` : `无法创建会话：${outerError.message}`;
      const errorNode = appendErrorMessage(message, {
        retry: () => {
          if (errorNode && errorNode.isConnected) errorNode.remove();
          submitPrompt();
        },
        edit: true,
        openModel: isModelError(outerError)
      });
      setHint('执行失败 · 可重试');
      announce(message);
    }
  } finally {
    state.submitting = false;
    state.submittingSid = null;
    if (state.submittingController === controller) state.submittingController = null;
    updateChatHeader();
    syncComposerState();
  }
}

async function retryPlanSubmit({sid, text, params, userNode, errorNode, originalValue}) {
  if (!sid) return;
  if (state.sid !== sid) {
    selectSession(sid);
    return;
  }
  if (isSessionBusy(sid) || state.submitting) {
    showToast('当前会话已有任务进行中，请等待完成或先停止');
    return;
  }
  if (errorNode && errorNode.isConnected) errorNode.remove();
  const prompt = $('#prompt');
  const controller = new AbortController();
  const activity = {kind: 'planning', action: 'submit', controller, sid};
  state.activities.set(sid, activity);
  syncComposerState();
  updateChatHeader();
  renderSessions();
  const pendingBubble = appendPendingAssistant('正在重试请求…');
  if (prompt && prompt.value.trim() === originalValue.trim()) {
    prompt.value = '';
    updatePromptMeta();
  }
  writeDraft(sid, '');
  setHint('正在理解任务…');
  announce('正在重试请求');
  try {
    const data = await api('/api/plans', {session_id: sid, message: text, rounds: 2, ...params.payload}, {
      signal: controller.signal,
      timeout: 95000
    });
    if (pendingBubble && pendingBubble.isConnected) pendingBubble.remove();
    if (state.sid === sid) {
      const pinnedBefore = isNearBottom();
      renderPlanResult(data, sid, {pinnedBefore});
      const hasWorkflow = data && data.kind === 'workflow' && Array.isArray(data.candidates) && data.candidates.length;
      setHint(hasWorkflow ? '已生成候选方案，请选择并确认执行' : '已回复');
      announce(hasWorkflow ? '已生成候选方案，请选择并确认执行' : '已收到回复');
    }
    loadSessions({quiet: true});
  } catch (error) {
    if (pendingBubble && pendingBubble.isConnected) pendingBubble.remove();
    if (error && error.name === 'AbortError') {
      if (userNode && userNode.isConnected) userNode.remove();
      writeDraft(sid, originalValue);
      if (state.sid === sid) {
        restorePromptIfEmpty(originalValue);
        appendNotice('已取消生成，输入内容已恢复。');
        setHint('已取消');
        announce('已取消生成');
      } else {
        announce('后台会话已取消生成');
      }
    } else if (state.sid === sid) {
      const nextError = appendErrorMessage(`请求失败：${error.message}`, {
        retry: () => retryPlanSubmit({sid, text, params, userNode, errorNode: nextError, originalValue}),
        edit: true,
        openModel: isModelError(error)
      });
      restorePromptIfEmpty(originalValue);
      setHint('执行失败 · 可重试');
      announce(`请求失败：${error.message}`);
    } else {
      writeDraft(sid, originalValue);
      showToast(`后台会话请求失败：${error.message}`);
    }
  } finally {
    if (state.activities.get(sid) && state.activities.get(sid).controller === controller) {
      state.activities.delete(sid);
    }
    syncComposerState();
    updateChatHeader();
  }
}

function insertQuickPrompt(text) {
  const prompt = $('#prompt');
  if (!prompt || prompt.disabled) return;
  const value = String(text || '').trim();
  if (!value) return;
  const current = prompt.value.trim();
  prompt.value = current ? `${current}\n${value}` : value;
  updatePromptMeta();
  saveCurrentDraft();
  prompt.focus();
  prompt.setSelectionRange(prompt.value.length, prompt.value.length);
  announce('示例任务已填入输入框，可修改后发送');
}

async function regenerateFromMessage(article) {
  if (!article || !state.sid) {
    showToast('当前没有可重新生成的会话');
    return;
  }
  const sid = state.sid;
  if (isSessionBusy(sid) || state.submitting) {
    showToast('当前会话已有任务进行中，请等待完成或先停止');
    return;
  }
  let previous = article.previousElementSibling;
  while (previous && !previous.classList.contains('user')) previous = previous.previousElementSibling;
  let text = '';
  if (previous) {
    text = previous._rawText || (previous.querySelector('.message-text')?.textContent || '');
  }
  text = String(text || '').trim();
  if (!text) {
    showToast('找不到对应的原始问题，无法重新生成');
    return;
  }
  const controller = new AbortController();
  state.activities.set(sid, {kind: 'planning', action: 'regenerate', controller});
  syncComposerState();
  updateChatHeader();
  renderSessions();
  const pending = appendPendingAssistant('正在重新生成回复…');
  setHint('正在重新生成…');
  announce('正在重新生成回复');
  try {
    const data = await api('/api/plans', {session_id: sid, message: text, rounds: 2, silent: true}, {
      signal: controller.signal,
      timeout: 95000
    });
    if (pending && pending.isConnected) pending.remove();
    if (state.sid === sid) {
      if (article.isConnected) article.remove();
      const pinnedBefore = isNearBottom();
      renderPlanResult(data, sid, {pinnedBefore});
      const hasWorkflow = data && data.kind === 'workflow' && Array.isArray(data.candidates) && data.candidates.length;
      setHint(hasWorkflow ? '已生成候选方案，请选择并确认执行' : '已回复');
      announce('已重新生成回复');
    }
    loadSessions({quiet: true});
  } catch (error) {
    if (pending && pending.isConnected) pending.remove();
    if (state.sid === sid) {
      if (error && error.name === 'AbortError') {
        setHint('已取消');
        announce('已取消重新生成');
      } else {
        appendErrorMessage(`重新生成失败：${error.message}`, {
          openModel: isModelError(error),
          retry: () => regenerateFromMessage(article)
        });
        setHint('执行失败 · 可重试');
        announce(`重新生成失败：${error.message}`);
      }
    }
  } finally {
    if (state.activities.get(sid) && state.activities.get(sid).controller === controller) {
      state.activities.delete(sid);
    }
    syncComposerState();
    updateChatHeader();
  }
}

function buildSessionReport() {
  const box = messagesBox();
  if (!box) return '';
  const detail = state.sessionDetail || {};
  const title = String(detail.title || $('#chat-title')?.textContent || '材料设计会话').trim();
  const lines = [`# ${title}`, '', `- 导出时间：${formatDateTime(new Date().toISOString())}`, ''];
  const nodes = $$('.message, .plan-card, .run-card', box);
  for (const node of nodes) {
    if (node.classList.contains('message')) {
      if (node.classList.contains('pending') || node.classList.contains('notice')) continue;
      const role = node.classList.contains('user') ? '你' : node.classList.contains('error') ? '系统' : '智能体';
      const text = node._rawText || node.querySelector('.message-text')?.textContent || node.textContent.trim();
      if (!String(text).trim()) continue;
      lines.push(`## ${role}`, '', String(text).trim(), '');
    } else if (node.classList.contains('plan-card')) {
      if (node.classList.contains('plan-confirmed')) {
        const name = node.querySelector('.plan-confirmed-title strong')?.textContent || '方案';
        const chips = $$('.skill-chip .chip-label', node).map(item => item.textContent);
        lines.push('## 已确认方案', '', name, '');
        if (chips.length) lines.push(`步骤：${chips.join(' → ')}`, '');
      } else if (node.classList.contains('plan-dismissed')) {
        lines.push('## 方案未执行', '');
      } else {
        lines.push('## 候选工作流', '');
        $$('.candidate', node).forEach(candidate => {
          const name = candidate.querySelector('.candidate-name')?.textContent;
          if (!name) return;
          const reason = candidate.querySelector('.candidate-reason')?.textContent;
          const steps = $$('.skill-chip .chip-label', candidate).map(item => item.textContent).join(' → ');
          lines.push(`- ${name}${reason ? `：${reason}` : ''}${steps ? `（${steps}）` : ''}`);
        });
        lines.push('');
      }
    } else if (node.classList.contains('run-card')) {
      const run = node._run || {};
      lines.push('## 工作流执行', '', `- 状态：${runStateText(run.status, run)}`);
      const stages = $$('.stage-call .stage-title', node).map(item => item.textContent);
      if (stages.length) lines.push(`- 步骤：${stages.join(' → ')}`);
      if (run.result && run.result.conclusion) {
        lines.push('', '### 结论', '', String(run.result.conclusion).trim());
      }
      const predictions = $$('.prediction-summary .prediction-item', node);
      if (predictions.length) {
        lines.push('', '### 性能预测', '');
        predictions.forEach(item => {
          const label = item.querySelector('dt')?.textContent || '';
          const value = item.querySelector('dd')?.textContent || '';
          lines.push(`- ${label}：${value}`);
        });
      }
      const nextSteps = $$('.next-steps li', node).map(item => item.textContent);
      if (nextSteps.length) {
        lines.push('', '### 下一步建议', '');
        nextSteps.forEach(step => lines.push(`- ${step}`));
      }
      lines.push('');
    }
  }
  return `${lines.join('\n').replace(/\n{3,}/g, '\n\n').trim()}\n`;
}

function exportReport() {
  const markdown = buildSessionReport();
  if (!markdown.trim()) {
    showToast('暂无可导出的对话内容');
    return;
  }
  const detail = state.sessionDetail || {};
  const title = String(detail.title || '材料设计会话').replace(/[\\/:*?"<>|]+/g, '_').slice(0, 60) || '材料设计会话';
  const blob = new Blob([markdown], {type: 'text/markdown;charset=utf-8'});
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = `${title}-报告.md`;
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
  showToast('已导出 Markdown 报告');
}

function bindEvents() {
  const composer = $('#composer');
  if (composer) {
    composer.addEventListener('submit', event => {
      event.preventDefault();
      submitPrompt();
    });
  }

  const prompt = $('#prompt');
  if (prompt) {
    prompt.addEventListener('input', () => {
      updatePromptMeta();
      saveCurrentDraft();
    });
    prompt.addEventListener('keydown', event => {
      if (event.key !== 'Enter' || event.shiftKey) return;
      if (state.composing || event.isComposing || event.keyCode === 229 || event.key === 'Process') return;
      event.preventDefault();
      const form = $('#composer');
      if (form && typeof form.requestSubmit === 'function') form.requestSubmit();
      else submitPrompt();
    });
    prompt.addEventListener('compositionstart', () => {
      state.composing = true;
    });
    prompt.addEventListener('compositionend', () => {
      state.composing = false;
    });
  }

  const stop = $('#stop-btn');
  if (stop) stop.addEventListener('click', () => stopCurrentActivity());

  $$('.chip-btn').forEach(chip => {
    chip.addEventListener('click', () => insertQuickPrompt(chip.dataset.prompt || ''));
  });

  const messages = $('#messages');
  if (messages) {
    messages.addEventListener('scroll', () => {
      if (isNearBottom()) {
        const button = $('#new-messages');
        if (button) button.hidden = true;
      }
    }, {passive: true});
    messages.addEventListener('click', event => {
      const copyButton = event.target.closest('[data-copy-code]');
      if (!copyButton) return;
      const wrap = copyButton.closest('.code-block-wrap');
      const code = wrap ? wrap.querySelector('pre code') : null;
      if (code) copyText(code.textContent, '已复制代码');
    });
  }

  const newMessages = $('#new-messages');
  if (newMessages) {
    newMessages.addEventListener('click', () => {
      scrollToBottom();
      if (prompt && !prompt.disabled) prompt.focus();
    });
  }

  const exportButton = $('#export-report');
  if (exportButton) exportButton.addEventListener('click', exportReport);

  const search = $('#session-search');
  if (search) {
    search.addEventListener('input', () => {
      state.sessionSearch = search.value || '';
      renderSessions();
    });
  }

  const sessionList = $('#session-list');
  if (sessionList) sessionList.addEventListener('click', handleSessionListClick);

  const toggleSessions = $('#toggle-sessions');
  if (toggleSessions) {
    toggleSessions.addEventListener('click', () => {
      const panel = $('#sessions-panel');
      if (panel && panel.classList.contains('drawer-open')) closeSessionsDrawer(true);
      else openSessionsDrawer();
    });
  }
  const sessionsClose = $('#sessions-close');
  if (sessionsClose) sessionsClose.addEventListener('click', () => closeSessionsDrawer(true));
  const sessionsBackdrop = $('#sessions-backdrop');
  if (sessionsBackdrop) sessionsBackdrop.addEventListener('click', () => closeSessionsDrawer(true));

  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    if (document.querySelector('dialog[open]')) return;
    const panel = $('#sessions-panel');
    if (panel && panel.classList.contains('drawer-open')) {
      event.preventDefault();
      closeSessionsDrawer(true);
      return;
    }
    if (isMobileLayout()) {
      const skills = $('#skills-panel');
      if (skills && !skills.classList.contains('collapsed')) {
        event.preventDefault();
        closeSkillsDrawerOnMobile(true);
      }
    }
  });

  document.addEventListener('pointerdown', event => {
    if (!isMobileLayout()) return;
    const skills = $('#skills-panel');
    if (!skills || skills.classList.contains('collapsed')) return;
    if (skills.contains(event.target)) return;
    const toggle = $('#toggle-skills');
    if (toggle && (event.target === toggle || toggle.contains(event.target))) return;
    if (event.target.closest && event.target.closest('dialog')) return;
    closeSkillsDrawerOnMobile(false);
  });

  const toggleSkills = $('#toggle-skills');
  if (toggleSkills) {
    toggleSkills.addEventListener('click', () => {
      const panel = $('#skills-panel');
      if (!panel) return;
      const collapsed = panel.classList.toggle('collapsed');
      toggleSkills.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
    });
  }

  const skillSearch = $('#skill-search');
  if (skillSearch) {
    skillSearch.addEventListener('input', () => {
      state.skillSearch = skillSearch.value || '';
      renderSkills();
    });
  }
  const skillClear = $('#skill-clear');
  if (skillClear) {
    skillClear.addEventListener('click', () => {
      state.skillSearch = '';
      if (skillSearch) skillSearch.value = '';
      renderSkills();
      if (skillSearch) skillSearch.focus();
    });
  }
  $$('.filter-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      state.skillFilter = tab.dataset.filter || 'all';
      renderSkills();
    });
  });
  const skillList = $('#skill-list');
  if (skillList) {
    skillList.addEventListener('click', event => {
      const card = event.target.closest('.skill-card');
      if (!card || !skillList.contains(card)) return;
      openSkillDetail(card.dataset.skillId, card);
    });
  }
  const skillClose = $('#skill-close');
  if (skillClose) skillClose.addEventListener('click', closeSkillDetail);
  const skillDialog = $('#skill-dialog');
  if (skillDialog) {
    skillDialog.addEventListener('click', event => {
      if (event.target === skillDialog) closeSkillDetail();
    });
    skillDialog.addEventListener('close', () => {
      const trigger = state.skillTrigger;
      state.skillTrigger = null;
      state.activeSkillId = null;
      if (trigger && trigger.isConnected && typeof trigger.focus === 'function') trigger.focus();
    });
  }
  const skillUse = $('#skill-use');
  if (skillUse) {
    skillUse.addEventListener('click', () => {
      const skill = skillById(state.activeSkillId);
      closeSkillDetail();
      if (!skill) return;
      const input = $('#prompt');
      if (!input || input.disabled) {
        showToast('当前会话任务进行中，完成后再引用 Skill');
        return;
      }
      const prefix = `请使用「${skill.name}」Skill（${skill.id}）：`;
      const current = input.value.trim();
      input.value = current ? `${prefix}${current}` : prefix;
      updatePromptMeta();
      saveCurrentDraft();
      input.focus();
      input.setSelectionRange(input.value.length, input.value.length);
      closeSkillsDrawerOnMobile(false);
      announce(`已引用 Skill：${skill.name}`);
    });
  }

  const modelSettings = $('#model-settings');
  if (modelSettings) {
    modelSettings.addEventListener('click', () => openModelSettings(modelSettings));
  }

  const newChat = $('#new-chat');
  if (newChat) {
    newChat.addEventListener('click', () => {
      closeSessionsDrawer(false);
      resetToEmptySession();
      const input = $('#prompt');
      if (input) input.focus();
      announce('已新建对话');
    });
  }

  const toastClose = $('#toast-close');
  if (toastClose) toastClose.addEventListener('click', hideToast);

  window.addEventListener('beforeunload', saveCurrentDraft);
}

async function init() {
  bindEvents();
  bindModelDialog();
  if (typeof window.matchMedia === 'function' && window.matchMedia('(max-width: 820px)').matches) {
    const panel = $('#skills-panel');
    if (panel) panel.classList.add('collapsed');
    const toggle = $('#toggle-skills');
    if (toggle) toggle.setAttribute('aria-expanded', 'false');
  }
  renderWelcome();
  updatePromptMeta();
  await Promise.allSettled([loadSkills(), loadConfig(), loadSessions()]);
  const saved = getStoredSid();
  if (saved) {
    state.sid = saved;
    storeSid(saved);
    clearMessagesDom();
    const box = messagesBox();
    if (box) box.append(el('p', 'messages-loading', '正在加载会话…'));
    updateChatHeader();
    renderSessions();
    await restoreSession(saved);
  } else {
    renderWelcome();
    syncComposerFromSession();
    setHint('空闲 · 可继续提问');
    updateChatHeader();
    renderSessions();
    syncComposerState();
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
    $('#graph-empty').hidden=nodes.length>0;$('#graph-status').textContent=`显示 ${nodes.length} 个节点、${links.length} 条关系${data.truncated?(data.total_relationships!=null?`（共 ${data.total_relationships} 条，已限制显示）`:'（已达到显示条数上限）'):''}`;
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
