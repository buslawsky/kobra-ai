class RecentSearches{constructor(limit=5){this.limit=Math.max(1,limit);this.items=[]}add(term){const x=term.trim();if(x)this.items=[x,...this.items.filter(v=>v!==x)].slice(0,this.limit)}list(){return [...this.items]}}

function extraValidation_5(records) {
  return records.flatMap(row => {
    const title = String(row.title ?? "").trim();
    if (!title || !Number.isInteger(row.quantity) || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
function extraSummary_5(records) {
  const valid = extraValidation_5(records);
  return { received: records.length, accepted: valid.length,
    rejected: records.length - valid.length };
}
