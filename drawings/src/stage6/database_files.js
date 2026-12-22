// size: 2000x1150
// out: images/stage6/database_files/01_run_twice.png
// Reader gets: run the load script twice; INSERT doubles the rows, CREATE OR REPLACE TABLE stays at 600.
text('the same load script, run twice',1000,110,70);
text('run 1',850,240,54); text('run 2',1450,240,54);

text('INSERT INTO',290,420,48); text('adds the rows again',290,490,38);
highlight(1270,370,360,110);
cyl(700,320,300,240); cyl(1300,320,300,240);
text('600 rows',850,460,48); text('1200 rows',1450,460,48);
arrow([[1030,440],[1150,420],[1270,440]],{stroke:BLUE});
text('twice the rows',1150,345,36,'middle',BLUE);

text('CREATE OR REPLACE',290,790,48); text('TABLE',290,850,48); text('builds the table new',290,915,38);
cyl(700,710,300,240); cyl(1300,710,300,240);
text('600 rows',850,850,48); text('600 rows',1450,850,48);
arrow([[1030,830],[1150,810],[1270,830]]);
text('same state',1150,760,40);
text('idempotent: run it again, nothing changes',1100,1060,48);
signature();
