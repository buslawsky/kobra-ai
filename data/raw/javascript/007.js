function sortEvents(xs){return [...xs].sort((a,b)=>Date.parse(a.startsAt)-Date.parse(b.startsAt))}
console.log(sortEvents([{startsAt:"2026-06-02"},{startsAt:"2026-05-30"}]));
