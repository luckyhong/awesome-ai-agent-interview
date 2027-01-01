"use strict";
const $ = (id) => document.getElementById(id);
let token = "", stage = 0, snapshot = null, job = null, approved = false, busy = false, generation = 0, cursor = 0;
const terminal = new Set(["succeeded","failed","cancelled"]);
const text = (id,value) => { $(id).textContent = value; };
const pretty = (value) => JSON.stringify(value,null,2);

function status(value,error=false) {
  text("status",value);
  $("status").classList.toggle("error",error);
}
function updateButtons() {
  const connected = Boolean(token);
  const ended = job && terminal.has(job.state);
  for (const id of ["token","course","task","connect"]) $(id).disabled = busy;
  $("query").disabled = !connected || busy;
  $("new-task").disabled = !connected || busy;
  $("preview").disabled = !connected || busy || Boolean(job);
  $("recover").disabled = !connected || busy || stage<23;
  $("approve").disabled = !snapshot || approved || busy || Boolean(job);
  $("submit").disabled = !snapshot || !approved || busy || Boolean(job);
  $("cancel").disabled = busy || (!snapshot && !job) || Boolean(ended);
}
function reset() {
  generation++; snapshot=null; job=null; approved=false; cursor=0;
  text("report","No preview yet. / 尚无预览。");
  text("report-summary","No preview yet. / 尚无预览。");text("digest","");$("report-details").open=false;
  text("receipt","No receipt yet. / 尚无回执。");
  $("events").replaceChildren();
  updateButtons();
}
function newTask() {
  $("task").value = "report-"+crypto.randomUUID();
  reset();
}
function headers() { return {"Authorization":"Bearer "+token,"Content-Type":"application/json"}; }
async function api(path,payload) {
  const res=await fetch(path,{method:payload===undefined?"GET":"POST",headers:headers(),
                             body:payload===undefined?undefined:JSON.stringify(payload),cache:"no-store"});
  const result=await res.json();
  if (!res.ok) throw new Error(result.reason || "request_failed");
  return result;
}
async function guarded(fn) {
  if (busy) return;
  busy=true;updateButtons();
  try { await fn(); } catch(e) { status(e.message,true); }
  finally {busy=false;updateButtons();}
}
function selection() {return {course:$("course").value,task:$("task").value};}
function exact() {return {course:snapshot.payload.course,task:snapshot.payload.task,digest:snapshot.digest};}
function renderPreview(result) {
  // TODO D22: bind the exact reviewed report and digest, show preview.
  status("TODO: renderPreview",true);
}
function renderEligibility(result) {
  if (result.status!=="answer") {text("evidence","No conclusion: "+result.reason);return;}
  const p=result.facts.get_progress, r=result.facts.get_rule;
  text("evidence",`Certificate eligible: ${result.eligible?"Yes / 是":"No / 否"}\nProgress: ${p.completed}/${p.total} · Score: ${p.score??"not required"}\nRequired lessons: ${r.required_lessons} · Required score: ${r.required_score??"none"}\nSource: ${r.citation.doc_id} v${r.citation.version}, paragraph ${r.citation.paragraph+1}`);
}
async function connect() {
  token=$("token").value.trim();reset();text("identity","Not connected");
  try {
    const session=await api("/api/session");
    stage=session.stage;text("identity",session.identity+" · fixture");
    $("token").value="";newTask();text("evidence","Select a course and check eligibility. / 请选择课程并查询。");
    status("Connected. / 已连接。");
  } catch(e) {token="";stage=0;throw e;}
}
async function approve() {
  // TODO D22: send explicit approval for exact(), update state on success.
  status("TODO: approve",true);
}
async function submit() {
  const fields=exact();
  if(stage<23) {
    const result=await api("/api/execute",fields);
    text("receipt",pretty(result));status("Saved · 已保存");snapshot=null;approved=false;return;
  }
  job=await api("/api/jobs",fields);status("Task "+job.state);
  monitor(generation);
}
async function cancel() {
  if (job) {
    job=await api("/api/jobs/"+encodeURIComponent(job.task)+"/cancel",{});
    status("Cancelled. No new report. / 已取消。");monitor(generation);
  } else {
    await api("/api/decision",{...exact(),decision:"cancel"});
    snapshot=null;approved=false;status("Cancelled. No report. / 已取消。");
  }
}
function appendEvent(row) {
  if (!Number.isSafeInteger(row.seq) || row.seq<=cursor) return;
  if (row.seq!==cursor+1) throw new Error("event_gap");
  const li=document.createElement("li");li.textContent=row.seq+" · "+row.state+(row.reason?" · "+row.reason:"");
  $("events").append(li);cursor=row.seq;
}
async function consumeEvents(response,epoch) {
  // TODO D24: parse complete SSE frames and update cursor, discard partial ones.
  throw new Error("TODO: consumeEvents");
}
let monitoring=-1;
async function monitor(epoch) {
  if (monitoring===epoch) return;
  monitoring=epoch;
  try {
    while (epoch===generation && job) {
      const task=job.task;
      if(stage>=24) {
        const response=await fetch("/api/jobs/"+encodeURIComponent(task)+"/events?after="+cursor+"&wait=2",{headers:headers(),cache:"no-store"});
        await consumeEvents(response,epoch);
      }
      if(epoch!==generation)return;
      const current=await api("/api/jobs/"+encodeURIComponent(task));
      if(epoch!==generation)return;
      job=current;status("Task "+job.state+(job.reason?" · "+job.reason:""));updateButtons();
      if(terminal.has(job.state)) {
        if(job.state==="succeeded"){
          const result=await api("/api/receipt",{course:job.course,task:job.task,digest:job.digest});
          if(epoch!==generation)return;
          text("receipt",pretty(result));status("Saved · 已保存（receipt restored）");
        }
        return;
      }
      await new Promise(resolve=>setTimeout(resolve,350));
    }
  } catch(e){if(epoch===generation)status("Connection or task lookup interrupted: "+e.message+". Recover to resume.",true);}
  finally {if(monitoring===epoch)monitoring=-1;}
}
async function recover() {
  reset();
  const found=await api("/api/jobs/"+encodeURIComponent($("task").value));
  job=found;$("course").value=job.course;
  text("report-summary","Existing task restored. This is not a new preview. / 已恢复原任务，不是新预览。");
  text("digest","Digest: "+job.digest);status("Restoring task / 恢复任务");
  monitor(generation);
}
$("connect").onclick=()=>guarded(connect);
$("query").onclick=()=>guarded(async()=>renderEligibility(await api("/api/eligibility",{course:$("course").value})));
$("preview").onclick=()=>guarded(async()=>renderPreview(await api("/api/preview",selection())));
$("approve").onclick=()=>guarded(approve);
$("submit").onclick=()=>guarded(submit);
$("cancel").onclick=()=>guarded(cancel);
$("recover").onclick=()=>guarded(recover);
$("new-task").onclick=()=>{newTask();status("New task. / 新任务。");};
$("course").onchange=()=>{reset();text("evidence","Check the selected course.");};
$("task").oninput=()=>{reset();};
updateButtons();
