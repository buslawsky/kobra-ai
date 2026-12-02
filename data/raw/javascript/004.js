async function loadTasks(fetcher=fetch){const r=await fetcher("/api/tasks.json");if(!r.ok)throw new Error("HTTP "+r.status);return (await r.json()).filter(x=>!x.completed)}
loadTasks().then(console.log).catch(console.error);
