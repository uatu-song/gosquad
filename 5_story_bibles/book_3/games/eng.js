const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///home/user/gosquad/Chess_Narrative_Engine_6.8.html');
const pgn="1. e4 d5 2. f3 d4 3. g3 e5 4. Nh3 Bb4 5. a3 Ba5 6. b4 Bb6 7. d3 Nc6 8. Nd2 Nf6 9. f4 exf4 10. gxf4 Bg4 11. Nf3 Qd7 12. Rg1 O-O-O 13. a4 Bxh3 14. a5 Bxf1 15. axb6 cxb6 16. Kxf1 Qh3+ 17. Kf2 Ng4+ 18. Ke2 Nxb4 19. Rxa7 Kd7 20. Rxb7+ Ke6 21. Rxb6+ Rd6 22. Rxb4 Kf6 23. e5+ Kf5 24. exd6 Re8+ 25. Kd2 Nf2 26. Rb5+ Kxf4 27. Qf1 Qxf3 28. d7 Qe3# 0-1";
const out=await p.evaluate((pgn)=>{
 const res={genres:Object.keys(genres),runs:{}};
 document.getElementById('game-notation').value=pgn;
 for(const g of res.genres){config.genre=g; try{analyzeGame();}catch(e){res.err=String(e)}
  res.runs[g]={plot:{conflict:plotStructure.conflictMove,climax:plotStructure.climaxMove,introEnd:plotStructure.introEnd},
   moves:parsedMoves.map(m=>{const c=m.categorization;const k=c.type==='tactic'?c.tactic:c.category;
    return {i:m.index,n:m.moveNumber,t:m.turn,raw:m.raw,piece:m.piece,src:m.sourceSquare,dst:m.destination,key:k,label:getCategoryLabel(k),tactics:(c.tactics||[]).map(x=>x.type),tropes:getTropes(k)}})};}
 return res;},pgn);
fs.writeFileSync('/tmp/b3/engine_out.json',JSON.stringify(out));
console.log(out.genres,out.err);const r=out.runs[out.genres[0]];console.log(r.plot);
for(const m of r.moves)console.log(m.n,m.t[0],m.raw,m.piece,m.src,m.dst,m.key,m.tactics.join('/'));
await b.close()})();
