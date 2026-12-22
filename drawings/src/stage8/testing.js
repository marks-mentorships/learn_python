// size: 2000x1000
// out: images/stage8/testing/01_refund_edges.png
// Reader gets: the refund changes at 7 and 14 days, so test both sides of each edge.
text('days before check-in',1000,110,60);
const X=d=>150+(d-2)*100;            // day 2 to day 19
highlight(X(6)-55,520,210,130); highlight(X(13)-55,520,210,130);
arrow([[120,560],[1000,562],[1890,560]]);
[[7,'7'],[14,'14']].forEach(([d,l])=>line(X(d)-50,260,X(d)-50,610,{strokeWidth:4}));
text('0%',(150+X(7))/2,360,90); text('50%',(X(7)+X(14))/2-50,360,90); text('100%',(X(14)+1850)/2,360,90);
text('less than 7 days',(150+X(7))/2,440,42,'middle',GREY);
text('7 to 13 days',(X(7)+X(14))/2-50,440,42,'middle',GREY);
text('14 days or more',(X(14)+1850)/2,440,42,'middle',GREY);
[6,7,13,14].forEach(d=>{ell(X(d),560,34,34,{fill:INK,fillStyle:'solid'});text(String(d),X(d),640,54);});
text('test points',X(10),790,50,'middle',BLUE);
arrow([[X(10)-160,765],[X(8),730],[X(7)+10,670]],{stroke:BLUE});
arrow([[X(10)+160,765],[X(12),730],[X(13)-10,670]]);
text('each edge: one test just below it, one on it',1000,900,48);
signature();
