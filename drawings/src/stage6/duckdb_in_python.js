// size: 2000x1200
// out: images/stage6/duckdb_in_python/01_inside_your_script.png
// Reader gets: DuckDB runs inside the script, reads a CSV file, a Parquet file or a DataFrame, and returns a list, a DataFrame or a file.
frame(640,180,720,760,'editor','report.py');
lines(['import duckdb','','duckdb.sql("SELECT ...")'],760,330,36,60);
highlight(770,620,460,120);
rect(730,540,540,300);
text('duckdb',1000,700,90); text('a library, no server',1000,780,40);

text('goes in',270,120,64); text('comes out',1730,120,64);

lines(['bookings.csv','B0001,L12,...'],100,280,40,56);
rect(60,215,430,170);
lines(['long.parquet','columns + types'],100,570,40,56);
rect(60,505,430,170);
lines(['bookings','a DataFrame'],100,860,40,56);
rect(60,795,430,170);

rect(1510,215,440,170);
lines(["[('cancelled', 86),","  ...]"],1535,280,34,56);
rect(1510,505,440,170);
lines(['status   bookings','cancelled      86'],1540,570,36,56);
rect(1510,795,440,170);
lines(['long.parquet','a new file'],1550,860,40,56);

arrow([[505,300],[610,360],[715,590]]);
arrow([[505,590],[610,640],[715,670]]);
arrow([[505,880],[610,850],[715,780]]);
arrow([[1285,590],[1390,360],[1495,300]]);
arrow([[1285,680],[1390,620],[1495,590]],{stroke:BLUE});
arrow([[1285,780],[1390,850],[1495,880]]);
text('.fetchall()',1730,440,44); text('.df()',1730,730,44,'middle',BLUE); text('COPY ... TO',1730,1020,44);
signature();
