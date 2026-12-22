// size: 2000x1100
// out: images/stage8/uv_projects/01_lock_file.png
// Reader gets: the lock file fixes one exact version, so two laptops end up equal.
const file=(x,title,a,b)=>{rect(x,250,520,300);text(title,x+260,325,52);line(x+30,355,x+490,357);text(a,x+260,440,46);text(b,x+260,505,46,'middle',GREY);};
file(60,'pyproject.toml','duckdb >= 2.0.1','what is allowed');
highlight(745,400,400,60);
file(690,'uv.lock','duckdb == 2.0.1','what you got');
arrow([[590,400],[635,385],[680,400]]); text('uv add',640,220,44);
const lap=(y,who)=>{rect(1420,y,500,240);text(who,1670,y+70,46);text('.venv/',1670,y+135,46);text('duckdb 2.0.1',1670,y+200,46);};
lap(110,"Linh's laptop"); lap(600,"Tuan's laptop");
arrow([[1220,340],[1300,240],[1405,210]]);
arrow([[1220,460],[1300,640],[1405,710]],{stroke:BLUE});
text('uv sync',1160,680,48,'middle',BLUE);
text('both laptops read the same lock file',700,960,50);
signature();
