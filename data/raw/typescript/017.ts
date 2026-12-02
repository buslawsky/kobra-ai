type Priority=1|2|3;
type Task={id:string;title:string;priority:Priority;done:boolean};
type Action={type:"add";title:string;priority:Priority}|{type:"toggle";id:string}|{type:"remove";id:string};
function reduceTasks(state:readonly Task[],action:Action):Task[]{
  switch(action.type){
    case "add": return [...state,{id:crypto.randomUUID(),title:action.title.trim(),priority:action.priority,done:false}];
    case "toggle": return state.map(t=>t.id===action.id?{...t,done:!t.done}:t);
    case "remove": return state.filter(t=>t.id!==action.id);
  }
}
function validTitle(value:unknown):value is string{return typeof value==="string"&&value.trim().length>0&&value.length<=80;}
function visible(state:readonly Task[],query:string):Task[]{const term=query.trim().toLowerCase();return state.filter(t=>t.title.toLowerCase().includes(term)).slice().sort((a,b)=>b.priority-a.priority||a.title.localeCompare(b.title));}
let tasks:Task[]=[];
const candidate:unknown="Prepare meeting notes";
if(validTitle(candidate))tasks=reduceTasks(tasks,{type:"add",title:candidate,priority:2});
console.log(visible(tasks,"meeting"));
