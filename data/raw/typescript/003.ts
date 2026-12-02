interface Clock{now():number}
class TtlMap<K,V>{private data=new Map<K,{value:V;expires:number}>();constructor(private clock:Clock,private ttl:number){}set(k:K,v:V){this.data.set(k,{value:v,expires:this.clock.now()+this.ttl})}get(k:K):V|undefined{const x=this.data.get(k);if(!x||x.expires<=this.clock.now()){this.data.delete(k);return undefined}return x.value}}
