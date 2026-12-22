// size: 2000x1000
// out: images/stage1/names_and_numbers/01_weeks_and_nights.png
// Reader gets: 17 nights are two full weeks (17 // 7) and three nights left over (17 % 7).
text('nights = 17',600,110,64);
const box=(col,row,n)=>{const x=150+col*135,y=180+row*170;rect(x,y,105,105);text(String(n),x+52,y+70,44);};
highlight(128,500,420,146);                     // the leftover nights
for(let n=1;n<=17;n++)box((n-1)%7,Math.floor((n-1)/7),n);
curve([[1105,190],[1145,210],[1145,420],[1105,450]]);
text('17 // 7  =  2',1200,305,64,'start');
text('full weeks',1200,385,48,'start',GREY);
text('17 % 7  =  3',1200,700,64,'start',BLUE);
text('nights left over',1200,780,48,'start',GREY);
arrow([[1180,685],[900,700],[560,590]],{stroke:BLUE});
text('each row is one week of 7 nights',150,860,44,'start');
signature();
