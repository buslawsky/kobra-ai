function countWords(s){const m=new Map();for(const w of s.toLowerCase().match(/[a-z]+/g)||[])m.set(w,(m.get(w)||0)+1);return m}
console.log([...countWords("red blue red")]);
