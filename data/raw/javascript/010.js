function totalsByCustomer(xs){return xs.reduce((m,x)=>{m.set(x.customerId,(m.get(x.customerId)||0)+x.amount);return m},new Map())}
