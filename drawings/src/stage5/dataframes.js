// size: 2000x1100
// out: images/stage5/dataframes/01_boolean_filter.png
// Reader gets: a condition gives True or False per row, the True rows move into a new table and keep their index numbers.
const rows=[['0','B0001','3','True'],['1','B0002','10','False'],['2','B0003','3','True'],['3','B0004','2','False'],['4','B0005','1','False']];
text('bookings',420,120,56);
highlight(60,255,100,90); highlight(60,455,100,90);        // the labels that survive
highlight(1440,475,100,90); highlight(1440,575,100,90);
text('index',110,215,40,'middle',GREY); text('booking_id',320,215,40); text('nights',580,215,40);
rect(180,240,520,520); line(480,240,480,760);
rows.forEach((r,i)=>{const y=240+i*104; if(i) line(180,y,700,y,{strokeWidth:2});
  text(r[0],110,y+70,48); text(r[1],330,y+70,46); text(r[2],590,y+70,46);
  rect(820,y+10,220,84,{strokeWidth:2.4}); text(r[3],930,y+68,46,'middle',r[3]==='True'?INK:GREY);});
text('nights == 3',930,215,44);
text('new table',1700,430,56);
text('index',1490,465,40,'middle',GREY);
rect(1560,480,370,200); line(1560,580,1930,580,{strokeWidth:2}); line(1800,480,1800,680);
text('0',1490,545,48); text('B0001',1680,545,46); text('3',1865,545,46);
text('2',1490,645,48); text('B0003',1680,645,46); text('3',1865,645,46);
arrow([[1060,295],[1240,330],[1410,500]],{stroke:BLUE});
arrow([[1060,500],[1220,620],[1410,620]],{stroke:BLUE});
text('True rows move',1230,240,44,'middle',BLUE);
text('the old index numbers stay: 0, then 2',1100,900,52);
signature();
