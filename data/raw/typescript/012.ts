type Result<T>={ok:true;value:T}|{ok:false;error:string};
function parsePort(s:string):Result<number>{const n=Number(s);return Number.isInteger(n)&&n>0&&n<65536?{ok:true,value:n}:{ok:false,error:"Invalid port"}}

type ExtraRow2 = { title?: string; quantity?: unknown };
function extraValidation_2(records: readonly ExtraRow2[]): ExtraRow2[] {
  return records.flatMap(row => {
    const title = row.title?.trim() ?? "";
    if (!title || typeof row.quantity !== "number" || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
