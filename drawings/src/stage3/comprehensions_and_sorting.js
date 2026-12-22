// size: 2000x1000
// out: images/stage3/comprehensions_and_sorting/01_select_from_where.png
// Reader gets: a comprehension has the three parts of SELECT, FROM, WHERE.
highlight(1335,185,590,100);
text('[',80,250,56);
text('b["booking_id"]',330,250,48);
text('for b in bookings',870,250,48);
text('if b["nights"] > 3',1620,250,48);
text(']',1950,250,56);
line(130,290,530,292); line(660,290,1080,288); line(1360,290,1880,292);
arrow([[330,305],[320,390],[330,460]]);
arrow([[870,305],[880,390],[870,460]]);
arrow([[1620,305],[1610,390],[1620,460]],{stroke:BLUE});
text('SELECT booking_id',330,530,48); text('the value',330,590,40,'middle',GREY);
text('FROM bookings',870,530,48); text('each row',870,590,40,'middle',GREY);
text('WHERE nights > 3',1620,530,48,'middle',BLUE); text('keep or skip',1620,590,40,'middle',GREY);
['B1   5 nights','B2   2 nights','B3   4 nights'].forEach((s,i)=>text(s,560,720+i*70,46,'start'));
line(540,765,880,815,{strokeWidth:2.4});
arrow([[970,790],[1090,775],[1210,790]]);
text("['B1', 'B3']",1500,810,60);
signature();
