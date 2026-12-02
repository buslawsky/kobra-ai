function parseCsv(text) {
  const [header, ...rows] = text.trim().split(/\r?\n/);
  const keys = header.split(",").map(key => key.trim());
  return rows.filter(Boolean).map(row =>
    Object.fromEntries(row.split(",").map((value, index) => [keys[index], value.trim()]))
  );
}
console.log(parseCsv("name,score\nMira,8\nOlek,9"));

function extraValidation_6(records) {
  return records.flatMap(row => {
    const title = String(row.title ?? "").trim();
    if (!title || !Number.isInteger(row.quantity) || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
function extraSummary_6(records) {
  const valid = extraValidation_6(records);
  return { received: records.length, accepted: valid.length,
    rejected: records.length - valid.length };
}
