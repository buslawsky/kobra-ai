function countWords(s){const m=new Map();for(const w of s.toLowerCase().match(/[a-z]+/g)||[])m.set(w,(m.get(w)||0)+1);return m}
console.log([...countWords("red blue red")]);

function extraValidation_2(records) {
  return records.flatMap(row => {
    const title = String(row.title ?? "").trim();
    if (!title || !Number.isInteger(row.quantity) || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
function extraSummary_2(records) {
  const valid = extraValidation_2(records);
  return { received: records.length, accepted: valid.length,
    rejected: records.length - valid.length };
}
