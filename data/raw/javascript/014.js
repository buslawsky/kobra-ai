async function loadTasks(fetcher=fetch){const r=await fetcher("/api/tasks.json");if(!r.ok)throw new Error("HTTP "+r.status);return (await r.json()).filter(x=>!x.completed)}
loadTasks().then(console.log).catch(console.error);

function extraValidation_4(records) {
  return records.flatMap(row => {
    const title = String(row.title ?? "").trim();
    if (!title || !Number.isInteger(row.quantity) || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
function extraSummary_4(records) {
  const valid = extraValidation_4(records);
  return { received: records.length, accepted: valid.length,
    rejected: records.length - valid.length };
}
