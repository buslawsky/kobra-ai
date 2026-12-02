const form=document.querySelector("#signup");
form?.addEventListener("submit",e=>{e.preventDefault();const email=new FormData(form).get("email")?.toString().trim()||"";document.querySelector("#message").textContent=email.includes("@")?"Ready":"Enter an email"});
