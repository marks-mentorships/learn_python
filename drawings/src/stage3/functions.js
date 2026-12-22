// size: 2000x1150
// out: images/stage3/functions/01_in_and_out.png
// Reader gets: values go in, one value comes back through return, print only writes to the screen.
highlight(1420,385,480,110);
text('850_000',330,250,54); text('price',330,310,40,'middle',GREY);
text('3',330,440,54); text('nights',330,500,40,'middle',GREY);
text('cleaning_fee=150_000',330,660,42); text('default, may be left out',330,720,38,'middle',GREY);
arrow([[490,235],[600,270],[745,350]]);
arrow([[400,430],[560,425],[745,430]]);
arrow([[560,645],[660,590],[745,520]],{strokeLineDash:[16,16]});
rect(760,280,460,320);
text('stay_cost',990,430,70); text('price * nights',990,500,40,'middle',GREY); text('+ cleaning_fee',990,550,40,'middle',GREY);
arrow([[1230,440],[1320,435],[1410,440]],{stroke:BLUE});
text('return',1320,395,50,'middle',BLUE);
text('2_700_000',1660,460,70); text('back to the caller',1660,560,42);
text('a function that only prints:',420,900,42);
rect(130,930,580,110); text('show_cost(500_000, 2)',420,1000,42);
arrow([[730,990],[850,960],[970,975]],{strokeWidth:2.4}); text('print',850,930,46);
frame(990,860,420,190,'terminal','screen');
text('1000000',1200,1000,48);
text('result is None',1650,975,46);
signature();
