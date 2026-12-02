type Book={title:string;year:number;tags:string[]};
const byTag=(xs:readonly Book[],tag:string):Book[]=>xs.filter(x=>x.tags.includes(tag));
