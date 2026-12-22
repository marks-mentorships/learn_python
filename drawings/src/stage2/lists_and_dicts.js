// size: 2000x1100
// out: images/stage2/lists_and_dicts/01_table_as_list.png
// Reader gets: one table row is one dictionary, a column name is a key, and the table is a list of them.
highlight(55,535,780,180); highlight(1085,540,620,180);
text('a table',450,120,58); text('the same rows in Python',1430,120,58);
text('a list of dictionaries',1430,180,42,'middle',GREY);
rect(60,240,760,670);
[340,530,720].forEach(y=>line(60,y,820,y));
[360,620].forEach(x=>line(x,240,x,910));
['booking_id','city','nights'].forEach((h,i)=>text(h,[210,490,720][i],305,42));
const rows=[['B0001','Hoi An','3'],['B0002','Sa Pa','10'],['B0003','Sa Pa','3']];
rows.forEach((r,i)=>{const y=340+i*190;
  r.forEach((v,j)=>text(v,[210,490,720][j],y+110,46));
  lines(['{"booking_id": "'+r[0]+'",',' "city": "'+r[1]+'",',' "nights": '+r[2]+'},'],1110,y+60,38,54);});
text('[',1070,300,60,'start'); text(']',1070,965,60,'start');
ell(720,627,110,90,{strokeWidth:2.4});
arrow([[765,665],[900,735],[1095,690]],{stroke:BLUE});
text('one cell',945,800,44,'middle',BLUE);
text('one row',950,600,46);
text('one',1830,620,46); text('dictionary',1830,672,46);
signature();
