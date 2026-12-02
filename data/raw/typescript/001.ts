type User={id:string;name:string;active:boolean};
const active=(xs:readonly User[]):User[]=>xs.filter(x=>x.active);
