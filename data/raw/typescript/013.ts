interface Clock{now():number}
class TtlMap<K,V>{private data=new Map<K,{value:V;expires:number}>();constructor(private clock:Clock,private ttl:number){}set(k:K,v:V){this.data.set(k,{value:v,expires:this.clock.now()+this.ttl})}get(k:K):V|undefined{const x=this.data.get(k);if(!x||x.expires<=this.clock.now()){this.data.delete(k);return undefined}return x.value}}

type ExtraRow3 = { title?: string; quantity?: unknown };
function extraValidation_3(records: readonly ExtraRow3[]): ExtraRow3[] {
  return records.flatMap(row => {
    const title = row.title?.trim() ?? "";
    if (!title || typeof row.quantity !== "number" || row.quantity < 0) return [];
    return [{ ...row, title }];
  });
}
