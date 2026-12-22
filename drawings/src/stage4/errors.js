// size: 2000x1200
// out: images/stage4/errors/01_bad_rows_tray.png
// Reader gets: a bad value goes to the bad rows tray, but a missing key stops the script.
text('rows',300,90,56);
const ys=[150,260,370,480,590];
const rows=['B1  nights "3"','B2  nights ""','B3  nights "2"','B4  nights "5"','B5  (no nights)'];
rows.forEach((r,i)=>{rect(60,ys[i],500,80);text(r,90,ys[i]+54,42,'start');});
rect(760,230,420,370);
lines(['try:','  int(row["nights"])'],800,390,38,70);
arrow([[575,400],[660,395],[745,400]]);

arrow([[1190,300],[1300,240],[1420,230]]);
text('good rows (3)',1680,120,50);
rect(1440,160,480,240);
lines(['B1  3','B3  2','B4  5'],1560,225,44,68);

highlight(1440,560,480,170);
arrow([[1190,500],[1310,560],[1420,630]]); text('ValueError',1140,665,42,'start');
text('bad rows (1)',1680,520,50);
line(1420,560,1440,740); line(1440,740,1920,740); line(1920,740,1940,560);
text('B2  ""',1680,635,44); text('not a whole number',1680,695,40,'middle',GREY);

arrow([[575,640],[720,720],[970,760],[970,880]],{stroke:BLUE});
lines(['KeyError: except ValueError','does not catch it'],120,830,42,55,'start',BLUE);
rect(720,900,500,110); text('the script stops',970,975,52);
signature();
