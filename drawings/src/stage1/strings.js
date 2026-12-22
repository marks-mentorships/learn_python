// size: 2000x1100
// out: images/stage1/strings/01_method_chain.png
// Reader gets: each string method hands a new string to the next one, from left to right.
text('raw_city  =  "  HANIO "',1000,100,60);
const cells=[' ',' ','H','A','N','I','O',' '];
cells.forEach((c,i)=>{const x=520+i*120;rect(x,160,120,130,c===' '?{fill:'#bbb',fillStyle:'hachure',hachureGap:16,fillWeight:1.5}:{});if(c!==' ')text(c,x+60,250,70);});
text('the shaded cells are spaces',1000,350,42,'middle',GREY);
highlight(1575,735,300,110);                      // the clean result
const step=(x,name,out)=>{rect(x,470,480,150);text(name,x+240,560,name.length>12?34:52);arrow([[x+240,635],[x+244,680],[x+240,735]]);text(out,x+240,815,64);};
step(100,'.strip()','"HANIO"');
step(760,'.title()','"Hanio"');
step(1420,'.replace("Hanio", "Hanoi")','"Hanoi"');
arrow([[540,230],[370,290],[340,455]]);
arrow([[590,545],[670,525],[750,545]],{stroke:BLUE});
arrow([[1250,545],[1330,525],[1410,545]]);
text('new string',670,440,40,'middle',BLUE);
text('each step returns a new string. raw_city does not change.',1000,970,48);
signature();
