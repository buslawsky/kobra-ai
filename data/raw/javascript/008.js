function createCache(now=Date.now){const m=new Map();return {set(k,v,ttl){m.set(k,{v,expires:now()+ttl})},get(k){const x=m.get(k);if(!x||x.expires<=now()){m.delete(k);return undefined}return x.v}}}
