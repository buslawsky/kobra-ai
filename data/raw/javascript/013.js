const form=document.querySelector("#signup");
form?.addEventListener("submit",e=>{e.preventDefault();const email=new FormData(form).get("email")?.toString().trim()||"";document.querySelector("#message").textContent=email.includes("@")?"Ready":"Enter an email"});

function extraValidation_3(records) {
  return records.flatMap(row => {
    const title = String(row.title ?? "").trim();
    if (!title || !Number.isInteger(row.quantity) || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
function extraSummary_3(records) {
  const valid = extraValidation_3(records);
  return { received: records.length, accepted: valid.length,
    rejected: records.length - valid.length };
}
