// size: 2000x1150
// out: images/stage5/cleaning/01_row_funnel.png
// Reader gets: every row that leaves the raw file is counted, from 620 rows down to 577 clean rows.
text('bookings_raw.csv',760,95,56);
const bar=(y,w,label)=>{rect(760-w/2,y,w,120);text(label,760,y+80,56);};
highlight(360,850,800,150);                                // the result to reach
bar(140,1240,'620 rows'); bar(380,1080,'600 rows'); bar(620,920,'585 rows'); bar(860,760,'577 clean rows');
[[260,'- 20 repeated rows'],[500,'- 15 without nights'],[740,'- 8 without a date']].forEach(([y,s],i)=>{
  arrow([[760,y+10],[764,y+55],[760,y+108]]);
  arrow([[800,y+60],[1100,y+45],[1430,y+60]],i===0?{stroke:BLUE}:{});
  text(s,1460,y+75,48,'start',i===0?BLUE:INK);});
text('drop_duplicates()',1460,385,38,'start',GREY);
text('dropna(subset=...)',1460,625,38,'start',GREY);
text('dropna(subset=...)',1460,865,38,'start',GREY);
signature();
