type Json=string|number|boolean|null|Json[]|{[key:string]:Json};
function isRecord(v:Json):v is {[key:string]:Json}{return typeof v==="object"&&v!==null&&!Array.isArray(v)}
