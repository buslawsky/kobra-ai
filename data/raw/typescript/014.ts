type Task={id:number;title:string;done:boolean};
function toggle(xs:readonly Task[],id:number):Task[]{return xs.map(t=>t.id===id?{...t,done:!t.done}:t)}

type ExtraRow4 = { title?: string; quantity?: unknown };
function extraValidation_4(records: readonly ExtraRow4[]): ExtraRow4[] {
  return records.flatMap(row => {
    const title = row.title?.trim() ?? "";
    if (!title || typeof row.quantity !== "number" || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
