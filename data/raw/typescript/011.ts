type User={id:string;name:string;active:boolean};
const active=(xs:readonly User[]):User[]=>xs.filter(x=>x.active);

type ExtraRow1 = { title?: string; quantity?: unknown };
function extraValidation_1(records: readonly ExtraRow1[]): ExtraRow1[] {
  return records.flatMap(row => {
    const title = row.title?.trim() ?? "";
    if (!title || typeof row.quantity !== "number" || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
