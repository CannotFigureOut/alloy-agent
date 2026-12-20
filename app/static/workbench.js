/* Direct UI for the bundled knowledge-graph and semantic-search Skills. */
const wb=s=>document.querySelector(s);
let literatureLastResult=null,graphRaw=null,currentGraphData=null,activePaperId='';

function jsonText(value){return JSON.stringify(value,null,2)}
function downloadJson(name,value){const blob=new Blob([jsonText(value)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;document.body.append(a);a.click();a.remove();URL.revokeObjectURL(url)}
function setFormBusy(form,value){form.querySelectorAll('button,input,select,textarea').forEach(el=>el.disabled=value)}
function showFeedback(selector,text,error=false){const el=wb(selector);el.textContent=text||'';el.classList.toggle('error',error)}
function linkButton(text,href){const a=document.createElement('a');a.className='button-link secondary';a.textContent=text;a.href=href;a.target='_blank';a.rel='noopener';return a}
function fileAsDataUrl(file){return new Promise((resolve,reject)=>{const reader=new FileReader();reader.onload=()=>resolve(reader.result);reader.onerror=()=>reject(reader.error||Error('读取文件失败'));reader.readAsDataURL(file)})}
function renderImages(selector,images){const root=wb(selector);root.replaceChildren();for(const item of images||[]){const figure=document.createElement('figure'),img=document.createElement('img'),cap=document.createElement('figcaption');img.src=item.url;img.alt=item.name;img.loading='lazy';cap.textContent=item.name;figure.append(img,cap);root.append(figure)}}

// ------------------------------ Intelligent retrieval ------------------------------
async function loadLiteratureStats(){
  try{const stats=await api('/api/workbench/literature/stats');const mdText=stats.markdown_lfs_missing?`${stats.markdown_count} 篇 Markdown（${stats.markdown_lfs_missing} 份待 Git LFS 下载）`:`${stats.markdown_count} 篇 Markdown`;const pdfText=stats.pdf_lfs_missing?`${stats.pdf_count}/${stats.pdf_total_count} 份 PDF 可用（${stats.pdf_lfs_missing} 份待 Git LFS 下载）`:`${stats.pdf_count} 份 PDF`;const dbText=stats.database_ready?`${stats.database_size_mb} MB`:stats.database_lfs_missing?'未就绪（Git LFS 指针）':'未就绪';const runtimeText=stats.runtime_ready?'可检索':'未就绪（请在仓库运行 git lfs pull）';const el=wb('#literature-stats');el.textContent=`本地语义库：${mdText} · ${pdfText} · 数据库 ${dbText} · 语义检索 ${runtimeText}`;el.title=(stats.runtime_issues||[]).join('\n');wb('#literature-catalog').href=stats.catalog_url}
  catch(e){wb('#literature-stats').textContent=e.message}
}
function scoreLine(row){const parts=[`最终分数 ${Number(row.score).toFixed(5)} (${row.score_type})`,`余弦 ${Number(row.similarity_score).toFixed(5)}`];if(row.rerank_score!==null&&row.rerank_score!==undefined)parts.push(`重排 ${Number(row.rerank_score).toFixed(5)}`);return parts.join(' · ')}
function renderLiteratureResult(result){
  const root=wb('#literature-results');root.replaceChildren();
  if(result.status==='error'){showFeedback('#literature-feedback',`${result.error?.code||'Error'}：${result.error?.message||'检索失败'}`,true);return}
  const ranking=result.data?.ranking||{},filters=result.data?.filters||{};
  showFeedback('#literature-feedback',`返回 ${result.data?.result_count||0} 条证据 · ${ranking.mode||''} · ${ranking.primary_score_type||''} · 语言 ${filters.language||'全部'}${filters.paper_id?' · '+filters.paper_id:''}`);
  for(const warning of result.warnings||[]){const p=document.createElement('p');p.className='warning-text';p.textContent=warning;root.append(p)}
  for(const row of result.evidence||[]){
    const card=document.createElement('article');card.className='evidence-card';
    const heading=document.createElement('div');heading.className='evidence-heading';
    const title=document.createElement('h3');title.textContent=`${row.rank}. ${row.title||row.paper_id}`;
    const badge=document.createElement('span');badge.className='score-badge';badge.textContent=scoreLine(row);heading.append(title,badge);
    const meta=document.createElement('p');meta.className='evidence-meta';meta.textContent=[row.paper_id,row.language,row.year,row.authors,row.doi&&`DOI ${row.doi}`,row.metadata_status].filter(Boolean).join(' · ');
    const text=document.createElement('blockquote');text.textContent=row.text;
    const citation=document.createElement('p');citation.className='citation';citation.textContent=row.citation||'';
    const actions=document.createElement('div');actions.className='toolbar-actions wrap';actions.append(linkButton('打开 Markdown',`/api/workbench/literature/source/${encodeURIComponent(row.paper_id)}/markdown`));if(row.source?.original_pdf_path){if(row.source.pdf_available)actions.append(linkButton('打开 PDF',`/api/workbench/literature/source/${encodeURIComponent(row.paper_id)}/pdf`));else{const note=document.createElement('span');note.className='warning-text';note.textContent='原 PDF 待 Git LFS 下载';actions.append(note)}}
    const details=document.createElement('details'),summary=document.createElement('summary'),pre=document.createElement('pre');summary.textContent='证据溯源与质量信息';pre.textContent=jsonText({chunk_id:row.chunk_id,evidence_id:row.evidence_id,supporting_chunk_ids:row.supporting_chunk_ids,source:row.source,quality_notes:row.quality_notes});details.append(summary,pre);
    card.append(heading,meta,text,citation,actions,details);root.append(card);
  }
  wb('#literature-export').disabled=false;
}
wb('#literature-search').onclick=()=>{wb('#literature-dialog').showModal();loadLiteratureStats()};
wb('#literature-close').onclick=()=>wb('#literature-dialog').close();
wb('#literature-export').onclick=()=>literatureLastResult&&downloadJson('alloy-literature-search.json',literatureLastResult);
wb('#literature-form').onsubmit=async event=>{
  event.preventDefault();const form=event.currentTarget;setFormBusy(form,true);wb('#literature-results').replaceChildren();wb('#literature-export').disabled=true;showFeedback('#literature-feedback','正在加载本地检索模型并搜索…');
  try{literatureLastResult=await api('/api/workbench/literature/search',{query:wb('#literature-query').value.trim(),top_k:Number(wb('#literature-top-k').value),language:wb('#literature-language').value||null,paper_id:wb('#literature-paper-id').value.trim()||null,mode:wb('#literature-mode').value});renderLiteratureResult(literatureLastResult)}catch(e){showFeedback('#literature-feedback',e.message,true)}finally{setFormBusy(form,false)}
};

// ------------------------------ Graph filters and details ------------------------------
const originalRenderKnowledgeGraph=renderKnowledgeGraph;
function uniqueSorted(values){return [...new Set(values.filter(Boolean))].sort((a,b)=>String(a).localeCompare(String(b),'zh-CN'))}
function fillSelect(select,values,first){const current=select.value;select.replaceChildren();const option=document.createElement('option');option.value='';option.textContent=first;select.append(option);for(const value of values){const item=document.createElement('option');item.value=value;item.textContent=value;select.append(item)}if([...select.options].some(o=>o.value===current))select.value=current}
function prepareGraphFilters(data){fillSelect(wb('#graph-paper-filter'),uniqueSorted(data.nodes.map(n=>n.paper_id)),'全部文献');fillSelect(wb('#graph-kind-filter'),uniqueSorted(data.nodes.map(n=>n.kind)),'全部类型');fillSelect(wb('#graph-relation-filter'),uniqueSorted(data.links.map(n=>n.type)),'全部关系')}
function filteredGraph(){
  if(!graphRaw)return {nodes:[],links:[],stats:{}};
  const query=wb('#graph-search').value.trim().toLowerCase(),paper=wb('#graph-paper-filter').value,kind=wb('#graph-kind-filter').value,relation=wb('#graph-relation-filter').value;
  const filtered=Boolean(query||paper||kind||relation);
  const matching=new Set(graphRaw.nodes.filter(node=>
    (!query||`${node.label} ${node.paper_id||''}`.toLowerCase().includes(query))&&
    (!paper||node.paper_id===paper)&&(!kind||node.kind===kind)
  ).map(node=>node.id));
  const links=graphRaw.links.filter(link=>
    (matching.has(link.source)||matching.has(link.target))&&(!relation||link.type===relation));
  const linked=new Set(links.flatMap(link=>[link.source,link.target]));
  const nodes=graphRaw.nodes.filter(node=>linked.has(node.id)||(!relation&&matching.has(node.id)));
  const stats={};for(const node of nodes)stats[node.kind]=(stats[node.kind]||0)+1;
  return {nodes,links,stats,filtered,truncated:graphRaw.truncated,total_relationships:graphRaw.total_relationships};
}
function clearGraphDetail(){
  const panel=wb('#graph-detail');
  const title=document.createElement('h3');
  title.textContent='节点详情';
  const hint=document.createElement('p');
  hint.textContent='点击节点查看类型、内容和来源文献。';
  panel.replaceChildren(title,hint);
}
function applyGraphFilters(){
  currentGraphData=filteredGraph();
  clearGraphDetail();
  originalRenderKnowledgeGraph(currentGraphData);
}
renderKnowledgeGraph=data=>{graphRaw=data;prepareGraphFilters(data);applyGraphFilters()};
for(const id of ['#graph-search','#graph-paper-filter','#graph-kind-filter','#graph-relation-filter'])wb(id).addEventListener(id==='#graph-search'?'input':'change',applyGraphFilters);
wb('#graph-reset').onclick=()=>{wb('#graph-search').value='';wb('#graph-paper-filter').value='';wb('#graph-kind-filter').value='';wb('#graph-relation-filter').value='';applyGraphFilters()};
wb('#graph-export').onclick=()=>currentGraphData&&downloadJson('knowledge-graph.json',currentGraphData);
function showGraphDetail(node){const panel=wb('#graph-detail');panel.replaceChildren();const title=document.createElement('h3');title.textContent=node.label||node.kind;const pre=document.createElement('pre');pre.textContent=jsonText({id:node.id,kind:node.kind,paper_id:node.paper_id,neighbors:node.degree});panel.append(title,pre);if(node.paper_id){const button=document.createElement('button');button.type='button';button.textContent='在论文库中打开';button.onclick=()=>openPaperInLibrary(node.paper_id);panel.append(button)}}
wb('#graph-canvas').addEventListener('click',event=>{
  if(!graphState)return;
  const node=graphNodeAt(graphWorldPoint(event));
  graphState.selectedNode=node;
  if(node)showGraphDetail(node);
  else clearGraphDetail();
  drawGraph();
});

// ------------------------------ Workbench tabs ------------------------------
function activateWorkbenchTab(id){document.querySelectorAll('[data-workbench-tab]').forEach(button=>button.classList.toggle('active',button.dataset.workbenchTab===id));document.querySelectorAll('.workbench-tab').forEach(section=>section.classList.toggle('active',section.id===id));if(id==='graph-library')loadPaperLibrary();if(id==='graph-maintenance')loadWorkbenchStatus();if(id==='graph-view'&&graphState)requestAnimationFrame(graphResize)}
document.querySelectorAll('[data-workbench-tab]').forEach(button=>button.onclick=()=>activateWorkbenchTab(button.dataset.workbenchTab));

// ------------------------------ Direct graph Q&A ------------------------------
wb('#kg-query-form').onsubmit=async event=>{
  event.preventDefault();
  const form=event.currentTarget;
  const local=wb('#kg-mode').value!=='query';
  const path=local?'/api/workbench/knowledge-graph/evidence':'/api/workbench/knowledge-graph/query';
  setFormBusy(form,true);
  showFeedback('#kg-query-feedback',local?'正在查找本机图谱证据…':'正在检索图谱并请求模型归纳…');
  wb('#kg-answer').replaceChildren();
  try{
    const result=await api(path,{question:wb('#kg-question').value.trim(),top_k:Number(wb('#kg-top-k').value)},{timeout:60000});
    const mode=local?'仅查本机证据':result.warnings?.length?'模型未返回结果，已展示证据':'模型问答';
    showFeedback('#kg-query-feedback',`${mode} · 召回 ${result.retrieved} 条 · ${result.method} · 关键词 ${(result.keywords||[]).join('、')}`);
    const answer=document.createElement('article');
    answer.textContent=result.answer;
    wb('#kg-answer').append(answer);
    for(const warning of result.warnings||[]){
      const note=document.createElement('p');
      note.className='warning-text';
      note.textContent=warning;
      wb('#kg-answer').append(note);
    }
    if(result.sources?.length){
      const list=document.createElement('ul');
      for(const source of result.sources){
        const li=document.createElement('li');
        li.textContent=`[来源 ${source.index}] ${source.title} (${source.paper_id})`;
        list.append(li);
      }
      wb('#kg-answer').append(list);
    }
    const details=document.createElement('details'),summary=document.createElement('summary'),pre=document.createElement('pre');
    summary.textContent='查看原始检索上下文';
    pre.textContent=result.context||'（无）';
    details.append(summary,pre);
    wb('#kg-answer').append(details);
  }catch(e){
    showFeedback('#kg-query-feedback',e.message,true);
  }finally{
    setFormBusy(form,false);
  }
};

// ------------------------------ Upload, parse, edit and build ------------------------------
wb('#paper-file').onchange=()=>{const file=wb('#paper-file').files[0];if(file&&!wb('#paper-id').value)wb('#paper-id').value=file.name.replace(/\.[^.]+$/,'').replace(/[^\w.\-\u4e00-\u9fff]+/g,'_')};
wb('#paper-parse-form').onsubmit=async event=>{
  event.preventDefault();const form=event.currentTarget,file=wb('#paper-file').files[0];if(!file)return;setFormBusy(form,true);showFeedback('#paper-feedback',`正在读取并解析 ${file.name}…`);wb('#paper-build-result').textContent='';
  try{const result=await api('/api/workbench/papers/parse',{file_name:file.name,content_base64:await fileAsDataUrl(file),paper_id:wb('#paper-id').value.trim()||null,language:wb('#paper-language').value,backend:wb('#paper-backend').value,table_strategy:wb('#paper-table').value,write_images:wb('#paper-images').checked,dpi:Number(wb('#paper-dpi').value),prefer_external_skill:wb('#paper-external').checked});activePaperId=result.paper_id;wb('#paper-id').value=result.paper_id;if(!wb('#paper-title').value)wb('#paper-title').value=result.paper_id;wb('#paper-markdown').value=result.markdown;renderImages('#paper-images-preview',result.images);showFeedback('#paper-feedback',`解析完成：${result.characters} 字符 · ${result.images.length} 张图片`)}catch(e){showFeedback('#paper-feedback',e.message,true)}finally{setFormBusy(form,false)}
};
async function saveCurrentPaper(){const pid=wb('#paper-id').value.trim(),markdown=wb('#paper-markdown').value;if(!pid||!markdown.trim())throw Error('请先填写 Paper ID 并解析或输入 Markdown');return api('/api/workbench/papers/save',{paper_id:pid,markdown})}
wb('#paper-save').onclick=async()=>{showFeedback('#paper-feedback','正在保存…');try{const result=await saveCurrentPaper();activePaperId=result.paper_id;showFeedback('#paper-feedback',`已保存 ${result.paper_id}，共 ${result.characters} 字符`)}catch(e){showFeedback('#paper-feedback',e.message,true)}};
async function buildCurrentPaper(backend){const pid=wb('#paper-id').value.trim(),markdown=wb('#paper-markdown').value,title=wb('#paper-title').value.trim()||pid;if(!pid||!markdown.trim())throw Error('请先填写 Paper ID 并准备 Markdown');return api('/api/workbench/knowledge-graph/build',{paper_id:pid,markdown,title,backend})}
async function runBuild(backend,button){button.disabled=true;showFeedback('#paper-feedback',backend==='graphrag'?'正在用 GraphRAG 建图…':'正在抽取知识并写入 Neo4j…');try{const result=await buildCurrentPaper(backend);wb('#paper-build-result').textContent=jsonText(result);showFeedback('#paper-feedback','知识图谱构建完成');await loadPaperLibrary();loadNavPerspectives()}catch(e){showFeedback('#paper-feedback',e.message,true);wb('#paper-build-result').textContent=e.message}finally{button.disabled=false}}
wb('#paper-build').onclick=event=>runBuild('native',event.currentTarget);wb('#paper-graphrag').onclick=event=>runBuild('graphrag',event.currentTarget);

// ------------------------------ Paper library ------------------------------
async function loadPaperLibrary(selected){
  const select=wb('#paper-library-select'),current=selected||select.value;try{const result=await api('/api/workbench/papers');select.replaceChildren(new Option('请选择',''));for(const paper of result.papers)select.append(new Option(`${paper.paper_id} (${paper.size_kb} KB · ${paper.images.length} 图)`,paper.paper_id));if(current&&[...select.options].some(o=>o.value===current)){select.value=current;await loadPaperDetail(current)}}catch(e){showFeedback('#paper-library-meta',e.message,true)}
}
async function loadPaperDetail(pid){if(!pid){wb('#paper-library-markdown').value='';return}showFeedback('#paper-library-meta','正在读取…');try{const result=await api(`/api/workbench/papers/${encodeURIComponent(pid)}`);activePaperId=pid;wb('#paper-library-markdown').value=result.markdown;wb('#paper-library-meta').textContent=`${pid} · ${result.paper.size_kb} KB · ${result.paper.images.length} 张图片`;wb('#paper-download').href=result.paper.markdown_url;wb('#paper-download').download=`${pid}.md`;wb('#paper-download').hidden=false;renderImages('#paper-library-images',result.paper.images)}catch(e){showFeedback('#paper-library-meta',e.message,true)}}
async function openPaperInLibrary(pid){activateWorkbenchTab('graph-library');await loadPaperLibrary(pid)}
wb('#paper-library-select').onchange=event=>loadPaperDetail(event.target.value);wb('#paper-library-refresh').onclick=()=>loadPaperLibrary();
wb('#paper-library-save').onclick=async()=>{const pid=wb('#paper-library-select').value;if(!pid)return;showFeedback('#paper-library-meta','正在保存校对…');try{await api('/api/workbench/papers/save',{paper_id:pid,markdown:wb('#paper-library-markdown').value});showFeedback('#paper-library-meta','校对内容已保存')}catch(e){showFeedback('#paper-library-meta',e.message,true)}};
wb('#paper-library-build').onclick=async event=>{const pid=wb('#paper-library-select').value;if(!pid)return;event.currentTarget.disabled=true;showFeedback('#paper-library-meta','正在重新构建图谱…');try{const result=await api('/api/workbench/knowledge-graph/build',{paper_id:pid,markdown:wb('#paper-library-markdown').value,title:pid,backend:'native'});showFeedback('#paper-library-meta','重新构建完成');wb('#paper-build-result').textContent=jsonText(result)}catch(e){showFeedback('#paper-library-meta',e.message,true)}finally{event.currentTarget.disabled=false}};

// ------------------------------ Maintenance ------------------------------
async function loadWorkbenchStatus(){
  wb('#workbench-status-output').textContent='正在读取…';
  try{
    const result=await api('/api/workbench/status'),cap=result.knowledge_graph?.capabilities||{};
    wb('#workbench-status-output').textContent=jsonText(result);
    const graphrag=cap.graphrag||{},graphButton=wb('#paper-graphrag');
    graphButton.disabled=!graphrag.ready_for_attempt;
    graphButton.title=graphrag.ready_for_attempt?'GraphRAG 环境已就绪':'需安装 neo4j-graphrag，并配置支持 embeddings 的接口后才能使用';
    const pdf2md=[...wb('#paper-backend').options].find(option=>option.value==='pdf2md_skill');
    if(pdf2md){pdf2md.disabled=cap.pdf2md_skill?.available===false;pdf2md.title=pdf2md.disabled?'需配置 PDF2MD_SKILL_DIR':''}
  }catch(e){wb('#workbench-status-output').textContent=e.message}
}
wb('#workbench-status-refresh').onclick=loadWorkbenchStatus;
wb('#graph-indexes').onclick=async event=>{event.currentTarget.disabled=true;try{wb('#workbench-status-output').textContent=jsonText(await api('/api/workbench/knowledge-graph/indexes',{}))}catch(e){wb('#workbench-status-output').textContent=e.message}finally{event.currentTarget.disabled=false}};
wb('#sync-form').onsubmit=async event=>{event.preventDefault();const form=event.currentTarget;setFormBusy(form,true);wb('#sync-result').textContent='正在执行…';try{const raw=wb('#sync-limit').value;const result=await api('/api/workbench/knowledge-graph/sync',{limit:raw===''?null:Number(raw),force:wb('#sync-force').checked,dry_run:wb('#sync-dry').checked});wb('#sync-result').textContent=jsonText(result);if(!wb('#sync-dry').checked){clearGeneratedGraph();loadNavPerspectives()}}catch(e){wb('#sync-result').textContent=e.message}finally{setFormBusy(form,false)}};

// Extend existing graph open behavior without changing the Skill implementation.
const originalGraphOpen=wb('#knowledge-graph').onclick;
wb('#knowledge-graph').onclick=event=>{activateWorkbenchTab('graph-view');originalGraphOpen(event);clearGeneratedGraph();loadNavPerspectives()};

// ------------------------------ Multi-perspective navigation ------------------------------
let navDrawSeq=0,navSelectionSeq=0,navDrawing=false;
function inlineFeedback(selector,text,error=false){const el=wb(selector);el.textContent=text||'';el.classList.toggle('error',error)}
function resetNavSelect(select,placeholder){
  select.replaceChildren(new Option(placeholder,''));
  select.disabled=true;
}
function graphScope(){
  return {
    perspective:wb('#nav-perspective').value||null,
    direction:wb('#nav-direction').value||null,
    paper_ids:selectedNavPapers(),
  };
}
function clearGeneratedGraph(){
  navDrawSeq++;
  navDrawing=false;
  renderKnowledgeGraph({nodes:[],links:[],stats:{}});
  wb('#graph-status').textContent='选择生成范围后，可查看文献知识图谱。';
  wb('#graph-empty').textContent='尚未生成图谱。';
  wb('#graph-export').disabled=true;
  setNavActionsEnabled();
}
function setNavActionsEnabled(){
  const paperSelect=wb('#nav-papers');
  const scope=graphScope();
  const draw=wb('#nav-draw');
  draw.disabled=navDrawing;
  draw.textContent=scope.paper_ids.length?    `生成所选 ${scope.paper_ids.length} 篇文献图谱`:    scope.perspective||scope.direction?'生成当前范围图谱':'生成全部文献图谱';
  wb('#nav-select-all').disabled=paperSelect.disabled||!paperSelect.options.length;
  wb('#nav-clear').disabled=scope.paper_ids.length===0;
}

async function loadNavPerspectives(){
  const seq=++navSelectionSeq;
  const perspectiveSelect=wb('#nav-perspective'),directionSelect=wb('#nav-direction');
  const currentPerspective=perspectiveSelect.value;
  inlineFeedback('#nav-feedback','');
  resetNavSelect(perspectiveSelect,'正在加载视角…');
  resetNavSelect(directionSelect,'请先选择视角');
  resetNavSelect(wb('#nav-papers'),'');
  setNavActionsEnabled();
  try{
    const result=await api('/api/workbench/knowledge-graph/navigation/perspectives');
    if(seq!==navSelectionSeq)return;
    const perspectives=result.perspectives||[];
    perspectiveSelect.replaceChildren(new Option(perspectives.length?'请选择视角':'暂无可用视角',''));
    for(const item of perspectives)perspectiveSelect.append(new Option(item,item));
    perspectiveSelect.disabled=perspectives.length===0;
    if(currentPerspective&&perspectives.includes(currentPerspective)){perspectiveSelect.value=currentPerspective;await loadNavDirections()}
    else if(!perspectives.length)inlineFeedback('#nav-feedback','暂无已标注视角的文献，请先构建知识图谱。');
  }catch(e){if(seq===navSelectionSeq){resetNavSelect(perspectiveSelect,'加载失败');inlineFeedback('#nav-feedback',e.message,true)}}
}
async function loadNavDirections(){
  const seq=++navSelectionSeq;
  clearGeneratedGraph();
  const perspective=wb('#nav-perspective').value;
  const directionSelect=wb('#nav-direction');
  const currentDirection=directionSelect.value;
  resetNavSelect(directionSelect,'正在加载方向…');
  resetNavSelect(wb('#nav-papers'),'');
  setNavActionsEnabled();
  inlineFeedback('#nav-feedback','');
  if(!perspective){directionSelect.replaceChildren(new Option('请先选择视角',''));return}
  try{
    const result=await api(`/api/workbench/knowledge-graph/navigation/directions?perspective=${encodeURIComponent(perspective)}`);
    if(seq!==navSelectionSeq)return;
    const directions=result.directions||[];
    directionSelect.replaceChildren(new Option(directions.length?'请选择研究方向':'该视角下暂无研究方向',''));
    for(const item of directions)directionSelect.append(new Option(item,item));
    directionSelect.disabled=directions.length===0;
    if(!directions.length)inlineFeedback('#nav-feedback',`【${perspective}】视角下暂无研究方向。`);
    else if(currentDirection&&directions.includes(currentDirection)){directionSelect.value=currentDirection;await loadNavPapers()}
  }catch(e){if(seq===navSelectionSeq){resetNavSelect(directionSelect,'加载失败');inlineFeedback('#nav-feedback',e.message,true)}}
}
async function loadNavPapers(){
  const seq=++navSelectionSeq;
  clearGeneratedGraph();
  const direction=wb('#nav-direction').value;
  const paperSelect=wb('#nav-papers');
  resetNavSelect(paperSelect,'正在加载文献…');
  setNavActionsEnabled();
  inlineFeedback('#nav-feedback','');
  if(!direction){paperSelect.replaceChildren();return}
  try{
    const result=await api(`/api/workbench/knowledge-graph/navigation/papers?direction=${encodeURIComponent(direction)}&perspective=${encodeURIComponent(wb('#nav-perspective').value)}`);
    if(seq!==navSelectionSeq)return;
    const papers=result.papers||[];
    paperSelect.replaceChildren();
    for(const paper of papers)paperSelect.append(new Option(`${paper.paper_id} · ${paper.title}`,paper.paper_id));
    paperSelect.size=Math.min(Math.max(papers.length,2),6);
    paperSelect.disabled=papers.length===0;
    setNavActionsEnabled();
    inlineFeedback('#nav-feedback',papers.length?`在【${direction}】方向下，共找到 ${papers.length} 篇文献`:'该方向下暂无文献。');
  }catch(e){if(seq===navSelectionSeq){resetNavSelect(paperSelect,'加载失败');inlineFeedback('#nav-feedback',e.message,true)}}
}
function selectedNavPapers(){return [...wb('#nav-papers').selectedOptions].map(option=>option.value)}
async function drawNavSubgraph(){
  const scope=graphScope();
  clearGeneratedGraph();
  const seq=navDrawSeq;
  navDrawing=true;
  setNavActionsEnabled();
  wb('#graph-empty').textContent='正在生成文献知识图谱…';
  inlineFeedback('#nav-feedback','正在读取文献及图谱关系…');
  try{
    const data=await api('/api/workbench/knowledge-graph/navigation/subgraph',{...scope,limit:1000},{timeout:25000});
    if(seq!==navDrawSeq||!wb('#graph-dialog').open)return;
    renderKnowledgeGraph(data);
    const count=data.paper_ids.length;
    wb('#graph-export').disabled=!count;
    if(!count)wb('#graph-empty').textContent='当前筛选范围没有文献。';
    inlineFeedback('#nav-feedback',count?`已纳入 ${count} 篇文献`:'当前筛选范围没有文献。');
  }catch(e){
    if(seq!==navDrawSeq)return;
    wb('#graph-empty').textContent='图谱生成失败。';
    inlineFeedback('#nav-feedback',e.message,true);
  }finally{if(seq===navDrawSeq){navDrawing=false;setNavActionsEnabled()}}
}
function changeNavPaperSelection(){
  clearGeneratedGraph();
  inlineFeedback('#nav-feedback','');
}
wb('#nav-perspective').onchange=loadNavDirections;
wb('#nav-direction').onchange=loadNavPapers;
wb('#nav-papers').onchange=changeNavPaperSelection;
wb('#nav-select-all').onclick=()=>{
  for(const option of wb('#nav-papers').options)option.selected=true;
  changeNavPaperSelection();
};
wb('#nav-clear').onclick=()=>{
  for(const option of wb('#nav-papers').options)option.selected=false;
  changeNavPaperSelection();
};
wb('#nav-draw').onclick=drawNavSubgraph;
wb('#graph-dialog').addEventListener('close',()=>{navDrawSeq++;navSelectionSeq++});
