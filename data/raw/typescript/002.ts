type Result<T>={ok:true;value:T}|{ok:false;error:string};
function parsePort(s:string):Result<number>{const n=Number(s);return Number.isInteger(n)&&n>0&&n<65536?{ok:true,value:n}:{ok:false,error:"Invalid port"}}
