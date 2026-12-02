const key = "task-board-demo";
const form = document.querySelector("#task-form");
const title = document.querySelector("#title");
const priority = document.querySelector("#priority");
const filter = document.querySelector("#filter");
const list = document.querySelector("#task-list");
const empty = document.querySelector("#empty");
function load() { try { const rows=JSON.parse(localStorage.getItem(key)||"[]"); return Array.isArray(rows)?rows:[]; } catch { return []; } }
let tasks = load();
function save() { localStorage.setItem(key,JSON.stringify(tasks)); }
function render() {
  const term=filter.value.trim().toLowerCase();
  const rows=tasks.filter(task=>task.title.toLowerCase().includes(term));
  list.replaceChildren(); empty.hidden=rows.length>0;
  for(const task of rows) {
    const item=document.createElement("li"); item.className="task"+(task.done?" done":"");
    item.dataset.priority=String(task.priority);
    const label=document.createElement("span"); label.textContent=task.title+" · priority "+task.priority;
    const button=document.createElement("button"); button.type="button"; button.dataset.id=task.id;
    button.textContent=task.done?"Reopen":"Complete"; item.append(label,button); list.append(item);
  }
}
form.addEventListener("submit",event=>{ event.preventDefault(); const clean=title.value.trim();
  if(!clean){title.focus();return;} tasks.push({id:crypto.randomUUID(),title:clean,priority:Number(priority.value),done:false});
  save(); form.reset(); render(); });
list.addEventListener("click",event=>{ const button=event.target.closest("button[data-id]"); if(!button)return;
  tasks=tasks.map(task=>task.id===button.dataset.id?{...task,done:!task.done}:task); save(); render(); });
filter.addEventListener("input",render); render();
