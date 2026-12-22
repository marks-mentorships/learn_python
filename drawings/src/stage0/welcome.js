// size: 2000x1200
// out: images/stage0/welcome/01_exercise_loop.png
// Reader gets: you edit and save a file, run it in tab 2, then press v in tab 1, and go round again until it passes.
frame(60,120,820,380,'editor','first_script.py');
lines(['print("Hello, data")','print("Nights booked:", 3 * 4)'],110,280,44,80);
text('your editor',470,85,46);

frame(1120,120,820,380,'terminal','');
lines(['(python-learn)','python exercises/stage0/first_script.py'],1160,250,38,56);
lines(['Hello, data','Nights booked: 12'],1160,385,42,60,'start',GREY);
text('tab 2: your commands',1530,85,46);

highlight(655,850,120,90);                      // the key that checks the work
frame(560,700,880,330,'terminal','python-learn');
text('v',715,915,80); text('check your work',800,910,46,'start');
text('tab 1: the course window',1000,1090,46);

arrow([[890,300],[1000,265],[1108,300]]);
text('save,',1000,190,44); text('then run',1000,240,44);
arrow([[1620,515],[1610,680],[1455,820]],{stroke:BLUE});
text('press v',1720,690,48,'middle',BLUE);
arrow([[548,820],[390,680],[380,515]]);
text('not passed yet?',190,690,44); text('edit again',190,745,44);
signature();
