type Task={id:number;title:string;done:boolean};
function toggle(xs:readonly Task[],id:number):Task[]{return xs.map(t=>t.id===id?{...t,done:!t.done}:t)}
