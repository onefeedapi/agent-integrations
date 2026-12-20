function audit(pages) {
  if (!Array.isArray(pages) || !pages.length) throw Error('Expected a nonempty array of pages');
  const seen=new Map(), duplicates=[], conflicts=[], unkeyed=[], rows=[];
  let received=0;
  for (const [i,p] of pages.entries()) {
    if (p?.code!=='ok' || !Array.isArray(p.data?.items)) throw Error('Check page '+(i+1));
    for (const item of p.data.items) {
      received++;
      if (typeof item?.text!=='string' || !item.text.trim()) throw Error('Missing text on page '+(i+1));
      const id=item.id;
      if(id==null || id===''){unkeyed.push(received);continue}
      if(typeof id!=='string'||!id.trim()) throw Error('Use string IDs to preserve precision');
      if(seen.has(id)){
        duplicates.push(id);
        if(seen.get(id)!==item.text) conflicts.push(id);
      } else {seen.set(id,item.text);rows.push(item)}
    }
  }
  return {received,unique:rows.length,duplicates,conflicts,unkeyed,rows};
}
