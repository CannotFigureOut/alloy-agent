/* Shared presentation model for conversation, clipboard and design export.
 * Only reads structured Skill outputs. Never parse an assistant's prose as a recipe. */
const MaterialDesign = (() => {
  const elements = 'mg si cu mn zn fe cr ti zr sc ni ag li sr er la v be b bi cd co eu ga pb sn ce mo al'.split(' ');
  const metrics = [['UTS','抗拉强度','MPa'],['YS','屈服强度','MPa'],['EL','伸长率','%']];
  const names = {
    extrusion:'挤压', sheet:'板材', cast:'铸造', forge:'锻造', forging:'锻造', am:'增材制造',
    artificial_aged:'人工时效', natural_aged:'自然时效', as_cast:'铸态', hpdc:'高压压铸',
    as_extruded:'挤压态', extruded:'挤压态', as_built:'成形态', solutionized:'固溶态',
    annealed:'退火态', rolled:'轧制态', coldworked:'冷加工态', peak_aged:'峰值时效',
    cyclic_aged:'循环时效', overaged:'过时效', underaged:'欠时效', heat_treatment:'热处理',
    post_extrusion_heat_treated:'挤压后热处理', post_build_heat_treated:'成形后热处理',
    lpbf:'激光粉末床熔融', waam:'电弧增材制造', formed_sheet:'板材成形', rolling:'轧制',
    transverse:'横向', longitudinal:'纵向', normal:'法向', '6xxx-sheet':'6xxx 板材', '6xxx-extrusion':'6xxx 挤压'
  };
  const processGroups = [
    ['铸造', [['pour_C','浇注温度','°C'],['die_C','模温','°C'],['gate_ms','gate_ms',''],['wall_mm','壁厚','mm'],['cooling','冷却参数','']]],
    ['成形', [['build_C','基板温度','°C'],['power','功率','W'],['scan_speed','扫描速度','mm/s'],['layer_um','层厚','μm'],['hatch_um','扫描间距','μm'],['scan_deg','扫描角度','°'],['arc_mode','电弧模式',''],['powder_h','粉末处理时间','h']]],
    ['固溶', [['ss','温度','°C'],['ssmin','保温','min']]],
    ['预拉伸', [['stretch','预拉伸量','%']]],
    ['自然时效', [['na_days','时间','天']]],
    ['人工时效', [['age','温度','°C'],['hours','时间','h']]],
    ['二级时效', [['age2','温度','°C'],['hours2','时间','h']]],
    ['三级时效', [['age3','温度','°C'],['hours3','时间','h']]],
    ['其他条件', [['cryo_h','深冷时间','h'],['peak_C','峰值温度','°C'],['rate_Cps','温度变化率','°C/s'],['direction','取样方向',''],['quality','质量标记',''],['context_extra','补充条件','']]]
  ];
  const list = x => Array.isArray(x) ? x : [];
  const present = x => x != null && x !== '' && x !== 'unknown';
  const valid = x => present(x) && Number.isFinite(Number(x)) && typeof x !== 'boolean';
  const label = x => present(x) ? (Object.hasOwn(names,x) ? names[x] : String(x)) : '';
  const unique = xs => [...new Set(xs.filter(Boolean))];
  const num = (x, digits=2) => valid(x) ? Number(x).toFixed(digits) : '—';
  const pad = n => String(n).padStart(2,'0');
  const keys = new Set([...elements, 'family','route','process','state', ...processGroups.flatMap(g=>g[1].map(f=>f[0]))]);
  const clean = text => String(text ?? '').replace(/[\r\n]+/g,' ').replace(/([\\|`*_<>[\]])/g,'\\$1');
  const designSteps = steps => list(steps).some(s => ['composition','process','performance'].includes(s));
  const isPlan = p => list(p?.candidates).some(c => designSteps(c.steps));
  const isRun = r => designSteps(r.input?.steps) || list(r.result?.outputs).some(o=>o && designSteps([o.skill_id]));
  const intro = (node,text) => {
    if (!node) return;
    const details=el('details','ds-intro');
    details.append(el('summary','',text),...Array.from(node.childNodes));
    node.append(details);
    node.classList.add('ds-planning');
  };

  function recipe(data, item, index, round) {
    // The predictor accepts both element symbols (Mg) and lower-case keys (mg).
    const input = Object.fromEntries(Object.entries(item.input || {}).map(([k,v])=>
      [elements.includes(k.toLowerCase()) ? k.toLowerCase() : k, v]));
    const inverse = data.mode === 'inverse';
    const chemistry = elements.filter(k => valid(input[k])).map(k=>[k[0].toUpperCase()+k.slice(1),input[k]]);
    const process = [];
    for (const [title, fields] of processGroups) {
      const values = fields.filter(([k])=>present(input[k])).map(([k,name,unit])=>({key:k,name,unit,value:input[k]}));
      if (values.length) process.push({title,values});
    }
    const other = Object.keys(input).filter(k=>!keys.has(k) && present(input[k]));
    if (other.length) process.push({title:'其他输入',values:other.map(k=>({key:k,name:k,value:input[k],unit:''}))});
    const path = unique([label(input.family),label(input.route),label(input.process),label(input.state)]).join(' · ')
      || label(data.profile) || (data.mode==='chem'?'仅成分粗筛':'工艺路线未提供');
    const values = metrics.map(([key,name,unit]) => {
      const value = item.pred?.[key];
      const cmp = item.comparison?.[key];
      const target = cmp?.threshold ?? data.targets?.[key];
      const margin = valid(cmp?.margin) ? Number(cmp.margin) : valid(target) && valid(value) ? value-target : null;
      const met = valid(value) && valid(target) ? (typeof cmp?.above==='boolean' ? cmp.above : margin>0) : null;
      return {key,name,unit:data.units?.[key] || unit,value,target,margin,met};
    });
    const goals = values.filter(v => valid(v.target));
    const passed = goals.filter(v => v.met === true).length;
    const warnings = unique([...list(item.warnings),...list(data.warnings)]);
    const support = item.support || data.support || {};
    return {index,round,path,chemistry,process,values,goals,passed,warnings,support,inverse,mode:data.mode,
      verified:data.experiment_verified===true, version:data.version,
      title:inverse?'候选 '+pad(index+1):'给定配方',state:label(input.state)};
  }

  function groups(run) {
    const out = new Map();
    for (const o of list(run?.result?.outputs)) {
      if (o?.skill_id!=='performance' || o.result?.status!=='ok') continue;
      const data=o.result.data;
      if (!data) continue;
      const round=Number(o.round)||1;
      const options = data.mode==='inverse' ? list(data.candidates) : [data];
      const recipes=options.map((row,i)=>row?.input && typeof row.input==='object' && row.pred ?
        recipe(data,row,i,round) : null).filter(r=>r && r.values.some(v=>valid(v.value)));
      if (!recipes.length) continue;
      const warnings = list(o.result.warnings);
      const signature=JSON.stringify([data.mode,data.profile,data.targets,data.units,data.experiment_verified,data.warnings,options,warnings]);
      if (!out.has(signature)) out.set(signature,{recipes,rounds:[],warnings});
      const group=out.get(signature);
      if (!group.rounds.includes(round)) group.rounds.push(round);
    }
    return [...out.values()];
  }

  const roundLabel=g=>'第 '+g.rounds.join('、')+' 轮';
  const grade=r=>!r.goals.length?'未设置目标':r.goals.some(v=>v.met===null)?'目标核对不全':
      r.passed===r.goals.length?'预测满足 '+r.passed+' 项目标':r.passed+' / '+r.goals.length+' 项满足目标';
  const processText=step=>step.values.map(f=>f.name+' '+label(f.value)+(f.unit?' '+f.unit:'')).join(' · ');
  const notes=(r,g)=>unique([...r.warnings,...g.warnings,
    list(r.support.outside).length?'超出训练范围的输入　'+r.support.outside.map(v=>typeof v==='string'?v:JSON.stringify(v)).join('、'):'',
    valid(r.support.el_mae_pp)?'伸长率参考组平均绝对误差 '+num(r.support.el_mae_pp)+' 个百分点。':'']);
  const delta=v=>!valid(v.margin)?'—':(v.margin>0?'+':v.margin<0?'−':'')+
    (Math.abs(v.margin)>0 && Math.abs(v.margin)<0.005?'<0.005':num(Math.abs(v.margin)))+' '+(v.key==='EL'?'个百分点':v.unit);
  function candidateText(r,g) {
    const lines=['### '+r.title+' · '+clean(r.path),'',grade(r)+' · '+(r.verified?'已标记实验验证':'模型预测，未经实验验证'),'',
      '**成分（wt%）**','',r.chemistry.map(([k,v])=>k+' '+v).join('　')||'未提供成分数据','',
      '**工艺条件**','',...r.process.map(step=>'- '+step.title+'　'+clean(processText(step)))];
    if (!r.process.length) lines.push(r.mode==='chem'?'仅成分粗筛，未采用工艺输入。':'未提供具体工艺参数。');
    if (r.process.some(s=>s.title==='固溶' && !s.values.some(v=>v.key==='ssmin'))) lines.push('- 固溶保温时间未提供');
    lines.push('','**预测性能**','','| 指标 | 预测值 | 目标下限（严格大于） | 余量 | 判断 |',
      '| --- | ---: | ---: | ---: | --- |');
    for (const v of r.values) {
      const target=valid(v.target)?v.target+' '+v.unit:'—';
      lines.push('| '+v.name+' | '+num(v.value)+' '+v.unit+' | '+target+' | '+delta(v)+' | '+
        (v.met===null?'—':v.met?'满足':'未满足')+' |');
    }
    lines.push('','未列出的成分和工艺参数未知。'+(r.version?'模型版本 '+clean(r.version):''));
    for (const note of notes(r,g)) lines.push('- '+clean(note));
    return lines.join('\n');
  }
  function documentText(run,sets,only) {
    const task=run.result?.requirements?.message||run.input?.message;
    const lines=[sets[0]?.recipes[0]?.inverse?'## 材料设计方案':'## 给定配方与性能预测'];
    if (task) lines.push('需求　'+clean(task));
    for (const [i,g] of sets.entries()) {
      if (only && i!==only.batch) continue;
      lines.push(roundLabel(g)+(g.rounds.length>1?' · 相同结果合并展示':''));
      for (const [j,r] of g.recipes.entries()) {
        if (!only || j===only.index) lines.push(candidateText(r,g));
      }
    }
    return lines.join('\n\n');
  }
  function report(detail) {
    const runs=list(detail?.timeline).filter(i=>(i.kind||i.type)==='run' && i.status==='completed');
    const sections=[];
    for (const run of runs) {
      const sets=groups(run);
      if (sets.length) sections.push(documentText(run,sets));
    }
    if (!sections.length) return '';
    return '# '+clean(detail.title||'材料设计')+'\n\n'+sections.join('\n\n---\n\n')+'\n';
  }

  function button(text, cls, click) {
    const b=el('button',cls,text);
    b.type='button';
    b.addEventListener('click',click);
    return b;
  }

  function comparison(g,choose) {
    const wrap=el('div','ds-scroll');
    const table=el('table','ds-compare');
    table.setAttribute('aria-label','成分、工艺与预测性能对比');
    const top=table.createTHead().insertRow();
    top.append(el('th','','指标'));
    for (const [i,r] of g.recipes.entries()) {
      const th=el('th');
      th.append(button(r.title,'ds-jump',()=>choose(i)));
      top.append(th);
    }
    const body=table.createTBody();
    function row(name,get) {
      const tr=body.insertRow();
      tr.append(el('th','',name));
      for (const r of g.recipes) {
        const cell=tr.insertCell();
        cell.textContent=get(r) ?? '—';
      }
    }
    row('路线',r=>r.path);
    const allKeys=get=>unique(g.recipes.flatMap(get));
    for (const key of allKeys(r=>r.chemistry.map(([k])=>k))) {
      row(key+' (wt%)',r=>r.chemistry.find(([k])=>k===key)?.[1]);
    }
    for (const title of allKeys(r=>r.process.map(s=>s.title))) {
      row(title,r=>{const s=r.process.find(x=>x.title===title);return s?processText(s):null;});
    }
    for (const [i,v] of g.recipes[0].values.entries()) {
      row(v.name+' ('+v.unit+')',r=>num(r.values[i].value)+(r.values[i].met===false?' 未满足':''));
    }
    row('目标核对',grade);
    wrap.append(table);
    return wrap;
  }

  function renderRecipe(host,r,g) {
    const section=(title,unit='')=>{
      const bar=el('div','ds-label');
      bar.append(el('strong','',title),el('span','',unit));
      host.append(bar);
    };
    section('合金成分','质量分数 · wt%');
    const grid=el('div','ds-chem');
    for (const [symbol,value] of r.chemistry) {
      const cell=el('div');
      cell.append(el('span','',symbol),el('b','',value));
      grid.append(cell);
    }
    if (r.chemistry.length) host.append(grid);
    else host.append(el('div','ds-tip','未提供成分数据'));
    section('工艺条件');
    const flow=el('div','ds-flow');
    for (const step of r.process) {
      const piece=el('div','ds-step');
      piece.append(el('strong','',step.title));
      for (const f of step.values) {
        const pair=el('div','ds-param');
        pair.append(el('span','',f.name),el('b','',label(f.value)+(f.unit?' '+f.unit:'')));
        piece.append(pair);
      }
      if (step.title==='固溶' && !step.values.some(v=>v.key==='ssmin')) piece.append(el('span','ds-missing','保温时间未提供'));
      flow.append(piece);
    }
    if (r.process.length) host.append(flow);
    else host.append(el('div','ds-tip',r.mode==='chem'?'仅成分粗筛，未采用工艺输入。':'未提供具体工艺参数。'));
    section('预测性能',r.verified?'已标记实验验证':'模型预测 · 未经实验验证');
    const stats=el('div','ds-stats');
    for (const v of r.values) {
      const cell=el('div',v.met===false?'ds-short':'');
      const line=el('div','ds-number',num(v.value));
      if (valid(v.value)) line.append(el('span','',v.unit));
      cell.append(el('span','',v.name),line);
      if (valid(v.target)) {
        cell.append(el('span','','目标 > '+v.target+' '+v.unit));
        if (v.met!==null) cell.append(el('b','', (v.met?'满足  ':'未满足  ')+delta(v)));
      }
      stats.append(cell);
    }
    host.append(stats);
    const alerts=notes(r,g);
    for (const note of alerts.filter(x=>/高压压铸|超出|外推|不适用|未发现预测值|禁止|需复测|与目标的差距/.test(x))) {
      host.append(el('div','ds-caution',note));
    }
    const foot=el('details','ds-notes');
    foot.append(el('summary','','未列参数未知，试制前需补齐 · 查看预测局限'));
    const ul=el('ul');
    for (const x of alerts) ul.append(el('li','',x));
    if (!alerts.length) ul.append(el('li','','预测值仅作筛选参考，需验证实际性能和可制造性。'));
    foot.append(ul);
    host.append(foot);
  }

  function render(host,run,sets) {
    let batch=sets.length-1;
    let index=0;
    const shell=el('section','ds-sheet');
    shell.setAttribute('aria-label','材料方案');
    const head=el('div','ds-head');
    const title=el('div','ds-title');
    const caption=el('span');
    const name=el('strong');
    title.append(caption,name);
    const badge=el('span','ds-grade');
    head.append(title,badge);
    const groupsBar=el('div','ds-groups');
    const tabs=el('div','ds-tabs');
    const choices=el('div','ds-choices');
    choices.setAttribute('role','group');
    choices.setAttribute('aria-label','选择候选配方');
    const compare=el('details','ds-all');
    const body=el('div','ds-body');
    body.setAttribute('aria-live','polite');
    const actions=el('div','ds-actions');
    const selectedText=()=>documentText(run,sets,{batch,index});
    actions.append(
      button('复制当前方案','primary',()=>copyText(selectedText(),'已复制当前方案的成分、工艺和预测性能')),
      button('导出当前方案','ghost',()=>{
        const r=sets[batch].recipes[index];
        downloadMarkdown(selectedText(),r.path+'-'+r.title,'方案');
      })
    );
    tabs.append(choices);
    shell.append(groupsBar,head,tabs,compare,body,actions);
    host.append(shell);
    function select(i) {
      index=i;
      const g=sets[batch];
      const r=g.recipes[index];
      caption.textContent=(r.inverse?'材料设计方案':'给定配方 · 性能预测')+'   /   '+roundLabel(g)+
        (g.rounds.length>1?' · 相同结果已合并':'');
      name.textContent=r.path;
      actions.querySelectorAll('button').forEach(b=>b.title=b.textContent+' · '+r.title);
      badge.textContent=grade(r);
      badge.classList.toggle('ds-warn',r.goals.length>r.passed);
      Array.from(choices.children).forEach((b,k)=>b.setAttribute('aria-pressed',String(i===k)));
      body.replaceChildren();
      renderRecipe(body,r,g);
    }
    function switchGroup(n) {
      batch=n;
      const g=sets[n];
      Array.from(groupsBar.children).forEach((b,k)=>b.setAttribute('aria-pressed',String(n===k)));
      choices.replaceChildren();
      const multiple=g.recipes.length>1;
      tabs.hidden=compare.hidden=!multiple;
      compare.open=false;
      compare.replaceChildren();
      if (multiple) {
        for (const [i,r] of g.recipes.entries()) choices.append(button(r.title,'ds-pick',()=>select(i)));
        const summary=el('summary','','对比全部 '+g.recipes.length+' 个候选');
        compare.append(summary,comparison(g,i=>{
          select(i);
          compare.open=false;
          choices.children[i].focus();
        }));
      }
      select(0);
    }
    if (sets.length>1) sets.forEach((g,i)=>groupsBar.append(button(roundLabel(g),'ds-pick',()=>switchGroup(i))));
    switchGroup(batch);
  }

  function missing(host,run) {
    const results=list(run.result?.outputs).filter(o=>o?.skill_id==='performance').map(o=>o.result).filter(Boolean);
    const warnings=unique(results.flatMap(p=>list(p.warnings)));
    const box=el('div','callout warn');
    const needInput=results.some(p=>p.status==='needs_input');
    box.append(el('strong','callout-title',needInput?'需要补充设计输入':'本次未生成可展示的配方'));
    const fallback=results.length?'未返回包含成分和预测值的候选，请查看运行报告。':'本次流程没有返回性能预测。可补充成分与工艺，或选择包含性能预测的设计流程。';
    box.append(el('p','',warnings[0]||fallback));
    host.append(box);
  }

  function reveal(card) {
    const box=messagesBox();
    if (!box || !box.contains(card)) return;
    box.scrollTop+=card.getBoundingClientRect().top-box.getBoundingClientRect().top-10;
  }
  return {isRun,isPlan,designSteps,intro,groups,render,report,reveal,missing};
})();
