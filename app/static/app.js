const $=s=>document.querySelector(s);let sid=null,busy=false,generation=0;
async function api(path,data){const r=await fetch(path,data===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});const body=await r.json();if(!r.ok)throw Error(typeof body.detail==='string'?body.detail:JSON.stringify(body.detail));return body}
function box(text,cls=''){const a=document.createElement('article');a.className=cls;a.textContent=text;$('#messages').append(a);a.scrollIntoView({block:'end'});return a}
function lock(value){busy=value;$('#send').disabled=value;$('#new').disabled=value;document.querySelectorAll('.confirm').forEach(b=>b.disabled=value)}
async function session(){if(!sid){sid=(await api('/api/sessions',{title:'材料设计对话'})).id;localStorage.setItem('alloy-session',sid)}return sid}
function showPlan(plan){if(!plan.candidates?.length){box(plan.reply);return}const a=box((plan.reply?plan.reply+'\n\n':'')+`已检索 ${plan.catalog.length} 个智能体介绍。\n${plan.planner}\n请选择候选工作流；确认后将逐步执行。`);for(const c of plan.candidates){const d=document.createElement('div');d.className='candidate';const t=document.createElement('strong');t.textContent=c.name;const p=document.createElement('p');p.textContent=c.reason+'\n'+c.steps.map(id=>plan.catalog.find(s=>s.id===id)?.name||id).join(' → ')+` · ${c.rounds} 轮`;const b=document.createElement('button');b.className='confirm';b.textContent='确认并执行';b.onclick=()=>execute(plan.id,c.id,a);d.append(t,p,b);a.append(d)}}
async function execute(pid,cid,a){if(busy)return;lock(true);try{const r=await api(`/api/plans/${pid}/confirm`,{candidate_id:cid});a.querySelectorAll('button').forEach(b=>b.remove());const progress=box('工作流已确认，准备执行…');let seen=0;while(true){const state=await api('/api/runs/'+r.id);for(const e of state.events.slice(seen)){if(e.type==='stage'){const row=document.createElement('div');row.className='step';row.textContent=`第 ${e.round} 轮 · ${e.title}：${e.status==='running'?'执行中':e.result?.status==='not_implemented'?'接口已检查，领域能力待实现':'已完成'}${e.note?'\n'+e.note:''}`;progress.append(row)}}seen=state.events.length;if(state.status!=='running'){box(state.error||state.result.conclusion,state.error?'error':'');break}await new Promise(r=>setTimeout(r,600))}}catch(e){box(e.message,'error')}finally{lock(false)}}
$('#composer').onsubmit=async e=>{e.preventDefault();if(busy)return;const message=$('#prompt').value.trim();if(!message)return;lock(true);box(message,'user');$('#prompt').value='';try{const plan=await api('/api/plans',{session_id:await session(),message});showPlan(plan)}catch(e){box(e.message,'error')}finally{lock(false)}};
$('#prompt').addEventListener('keydown',e=>{
    if(e.key!=='Enter'||e.isComposing||e.keyCode===229)return;
    e.preventDefault();
    if(e.metaKey||e.ctrlKey){
        const input=e.currentTarget;
        if(input.value.length-(input.selectionEnd-input.selectionStart)>=input.maxLength)return;
        input.setRangeText('\n',input.selectionStart,input.selectionEnd,'end');
        input.dispatchEvent(new Event('input',{bubbles:true}));
        return;
    }
    if(!busy)$('#composer').requestSubmit();
});
$('#new').onclick=()=>{sid=null;localStorage.removeItem('alloy-session');$('#messages').replaceChildren();box('新对话已就绪，请描述任务。')};
(async()=>{try{const skills=await api('/api/skills');for(const s of skills){const d=document.createElement('div');d.className='skill';const n=document.createElement('strong');n.textContent=s.name;const p=document.createElement('p');p.textContent=s.description;const b=document.createElement('span');b.className='badge';b.textContent=s.status==='planned'?'待实现 · 可编排':s.status;d.append(n,p,b);$('#skills').append(d)}sid=localStorage.getItem('alloy-session');if(sid){const state=await api('/api/sessions/'+sid);if(state.messages.length){$('#messages').replaceChildren();for(const m of state.messages)box(m.content,m.role==='user'?'user':'')}for(const plan of state.plans||[])showPlan(plan);for(const run of state.runs.filter(r=>r.status==='running'))box('已有运行中的任务：'+run.id)}}catch(e){box(e.message,'error')}})();

$('#model-settings').onclick=async()=>{
    $('#model-dialog').showModal();$('#model-feedback').textContent='读取配置…';$('#model-key').value='';
    try{const s=await api('/api/model-settings');$('#model-url').value=s.base_url;$('#model-name').value=s.model_name;$('#model-key').placeholder=s.has_api_key?'已保存密钥，留空保留':'输入 API Key';$('#model-feedback').textContent='当前模式：'+s.mode}catch(e){$('#model-feedback').textContent=e.message}
};
$('#model-close').onclick=()=>$('#model-dialog').close();
async function modelAction(test){
    const form=$('#model-form');if(!form.reportValidity())return;
    const controls=[...form.querySelectorAll('button,input')];controls.forEach(e=>e.disabled=true);
    $('#model-feedback').textContent=test?'正在测试模型连接…':'正在保存配置…';
    try{const s=await api('/api/model-settings'+(test?'/test':''),{base_url:$('#model-url').value,api_key:$('#model-key').value,model_name:$('#model-name').value});$('#model-feedback').textContent=s.message;if(!test){$('#model-key').value='';$('#model-key').placeholder='已保存密钥，留空保留';$('#status').textContent='当前模型：'+s.model_name+' · 配置已生效'}}catch(e){$('#model-feedback').textContent=e.message}finally{controls.forEach(e=>e.disabled=false)}
}
$('#model-test').onclick=()=>modelAction(true);
$('#model-form').onsubmit=e=>{e.preventDefault();modelAction(false)};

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
