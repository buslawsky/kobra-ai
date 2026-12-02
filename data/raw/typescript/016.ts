type Row={category:string;amount:number};
function sums(xs:readonly Row[]):Map<string,number>{const m=new Map<string,number>();for(const x of xs)m.set(x.category,(m.get(x.category)??0)+x.amount);return m}

type ExtraRow6 = { title?: string; quantity?: unknown };
function extraValidation_6(records: readonly ExtraRow6[]): ExtraRow6[] {
  return records.flatMap(row => {
    const title = row.title?.trim() ?? "";
    if (!title || typeof row.quantity !== "number" || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
