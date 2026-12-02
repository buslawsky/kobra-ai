async function retry(fn,n=3){let error;for(let i=0;i<n;i++){try{return await fn()}catch(e){error=e}}throw error}
retry(()=>Promise.resolve("saved")).then(console.log);
