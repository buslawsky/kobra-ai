function normalizeQuery(v){return v.trim().toLowerCase()}
const items=[{name:"Canvas bag"},{name:"Steel bottle"}];
console.log(items.filter(x=>x.name.toLowerCase().includes(normalizeQuery(" bottle "))));

function extraValidation_1(records) {
  return records.flatMap(row => {
    const title = String(row.title ?? "").trim();
    if (!title || !Number.isInteger(row.quantity) || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
function extraSummary_1(records) {
  const valid = extraValidation_1(records);
  return { received: records.length, accepted: valid.length,
    rejected: records.length - valid.length };
}
