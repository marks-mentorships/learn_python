// size: 2000x1000
// out: images/stage7/pages_and_retries/01_backoff_timeline.png
// Reader gets: retry a 503 with a wait that doubles, and do not retry a 404.
text('GET /rate',90,110,56,'start');
highlight(1600,230,200,100);
line(100,400,1900,398);
[[200,'503'],[760,'503'],[1700,'200']].forEach(([x,code])=>{ell(x,400,40,40,{fill:INK,fillStyle:'solid'});text(code,x,305,70);});
text('try 1',200,480,44); text('try 2',760,480,44); text('try 3',1700,480,44);
curve([[220,520],[480,575],[740,520]]); text('wait 1 s',480,640,52);
curve([[780,520],[1230,600],[1680,520]],{stroke:BLUE}); text('wait 2 s, twice as long',1230,660,52,'middle',BLUE);
line(100,720,1900,722,{strokeWidth:1.6});
text('GET /listings/L99',90,810,56,'start');
line(100,890,520,890); ell(200,890,40,40,{fill:INK,fillStyle:'solid'});
text('404',660,915,70); text('stop: no retry, the answer will not change',800,910,46,'start');
signature();
