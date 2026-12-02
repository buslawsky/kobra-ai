function parseCsv(text) {
  const [header, ...rows] = text.trim().split(/\r?\n/);
  const keys = header.split(",").map(key => key.trim());
  return rows.filter(Boolean).map(row =>
    Object.fromEntries(row.split(",").map((value, index) => [keys[index], value.trim()]))
  );
}
console.log(parseCsv("name,score\nMira,8\nOlek,9"));
