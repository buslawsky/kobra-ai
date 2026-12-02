function normalizeQuery(v){return v.trim().toLowerCase()}
const items=[{name:"Canvas bag"},{name:"Steel bottle"}];
console.log(items.filter(x=>x.name.toLowerCase().includes(normalizeQuery(" bottle "))));
