type Listener<T>=(v:T)=>void;
class EventHub<T>{private listeners=new Set<Listener<T>>();subscribe(fn:Listener<T>):()=>void{this.listeners.add(fn);return()=>{this.listeners.delete(fn)}}publish(v:T){for(const fn of this.listeners)fn(v)}}
