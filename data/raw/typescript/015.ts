type Json=string|number|boolean|null|Json[]|{[key:string]:Json};
function isRecord(v:Json):v is {[key:string]:Json}{return typeof v==="object"&&v!==null&&!Array.isArray(v)}

type ExtraRow5 = { title?: string; quantity?: unknown };
function extraValidation_5(records: readonly ExtraRow5[]): ExtraRow5[] {
  return records.flatMap(row => {
    const title = row.title?.trim() ?? "";
    if (!title || typeof row.quantity !== "number" || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
