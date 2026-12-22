// size: 2000x1100
// out: images/stage0/python_and_uv/01_path_search.png
// Reader gets: with the environment active, the shell finds the course's python first.
text('you type:  python',1000,100,60);
text('the shell searches PATH from left to right',1000,180,46);
arrow([[140,265],[600,250],[1100,265],[1860,255]]);

highlight(85,350,1050,120);
rect(80,320,1060,620);
text('1. ~/learn_python/.venv/bin',610,425,52);
text('python   (3.13)',610,530,48);
line(130,590,1090,588,{strokeWidth:2});
text('packages of this environment:',610,665,42,'middle',GREY);
lines(['pandas 3.1.2','duckdb 2.0.1'],190,750,44,80);
lines(['requests 2.34.2','pytest 9.2.0'],650,750,44,80);

rect(1340,320,580,620);
text('later: /usr/bin',1630,425,52);
text('python3  (system)',1630,530,48);
line(1390,590,1870,588,{strokeWidth:2});
lines(['no pandas','no duckdb'],1630,750,44,80,'middle',GREY);

arrow([[610,1050],[595,1005],[610,955]],{stroke:BLUE});
text('first match wins',660,1035,48,'start',BLUE);
signature();
