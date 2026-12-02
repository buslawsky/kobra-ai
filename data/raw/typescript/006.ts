type Row={category:string;amount:number};
function sums(xs:readonly Row[]):Map<string,number>{const m=new Map<string,number>();for(const x of xs)m.set(x.category,(m.get(x.category)??0)+x.amount);return m}
