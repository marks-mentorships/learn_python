// size: 2000x1150
// out: images/stage2/if_and_for/01_running_total.png
// Reader gets: the loop takes one booking at a time, and only confirmed ones add their nights to the total.
highlight(90,470,1780,100);
text('for booking in bookings:',100,90,52,'start');
const xs=[480,840,1200,1560];
[['Hue','3','confirmed'],['Hanoi','2','confirmed'],['Hue','7','cancelled'],['Hue','4','confirmed']].forEach((b,i)=>{
  const x=xs[i]; rect(x-140,140,280,210); text(b[0],x,200,44); text(b[1]+' nights',x,260,44); text(b[2],x,320,42);
  arrow([[x,365],[x+4,420],[x,475]]);});
rect(100,485,1760,80,{strokeWidth:2.6});
text('if status == "confirmed":',980,540,48);
[0,1,3].forEach(i=>{const x=xs[i]; arrow([[x,575],[x+4,660],[x,740]]); text('+ '+[3,2,0,4][i],x+55,670,44);});
arrow([[1215,575],[1260,650],[1390,660]],{stroke:BLUE});
text('turned away',1300,720,42,'middle',BLUE);
text('total',120,830,52);
text('0',260,832,60);
['3','5','5','9'].forEach((v,i)=>{rect(xs[i]-80,755,160,110);text(v,xs[i],832,60);});
[[295,392],[575,745],[935,1105],[1295,1465]].forEach(([a,b])=>arrow([[a,810],[(a+b)/2,806],[b,810]],{strokeWidth:2.4}));
text('set to 0 before the loop',320,960,40,'middle',GREY);
text('no change',1200,930,40,'middle',GREY);
signature();
