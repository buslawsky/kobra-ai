type Check<T>=(v:unknown)=>v is T;
function requireValue<T>(v:unknown,check:Check<T>):T{if(!check(v))throw new TypeError("Invalid input");return v}
