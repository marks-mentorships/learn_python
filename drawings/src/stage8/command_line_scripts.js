// size: 2000x1100
// out: images/stage8/command_line_scripts/01_three_outputs.png
// Reader gets: a script takes arguments and gives back a result, a log and an exit code that the scheduler reads.
text('arguments',260,330,52);
lines(['data/listings.csv','--city Hue'],260,420,40,60,'middle');
arrow([[470,500],[560,480],[650,500]]);
rect(660,350,420,320); text('rooms.py',870,530,60);
arrow([[1090,400],[1170,260],[1290,200]]);
text('standard output (the result)',1320,150,42,'start',GREY);
text('Hue: 5 listings',1320,225,46,'start');
arrow([[1090,510],[1190,495],[1290,500]]);
text('standard error (the log)',1320,450,42,'start',GREY);
text('INFO:root:loaded 24 rows',1320,525,44,'start');
highlight(1310,740,390,90);
arrow([[1090,630],[1170,760],[1290,800]],{stroke:BLUE});
text('exit code 0 or 1',1320,805,52,'start');
arrow([[1480,840],[1450,910],[1370,940]]);
ell(1280,950,150,150); line(1280,950,1280,900); line(1280,950,1315,965);
text('scheduler',1090,965,48);
signature();
