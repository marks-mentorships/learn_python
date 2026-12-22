// size: 2000x1200
// out: images/stage5/joins_and_groups/01_join_then_group.png
// Reader gets: merge adds the city to each booking, then groupby makes one result row per city.
const table=(x,y,title,head,rows,ws)=>{const w=ws.reduce((a,b)=>a+b,0);text(title,x+w/2,y-70,46);
  let cx=x;head.forEach((h,i)=>{text(h,cx+ws[i]/2,y-18,34,'middle',GREY);cx+=ws[i];});
  rect(x,y,w,rows.length*80);rows.forEach((r,j)=>{if(j)line(x,y+j*80,x+w,y+j*80,{strokeWidth:2});let c=x;
    r.forEach((v,i)=>{text(v,c+ws[i]/2,y+j*80+55,40);c+=ws[i];});});};
table(60,140,'bookings',['booking_id','listing_id','amount_vnd'],[['B1','L1','900'],['B2','L2','400'],['B3','L1','600']],[190,190,220]);
table(60,700,'listings',['listing_id','city'],[['L1','Hue'],['L2','Hanoi']],[220,220]);
highlight(870,370,130,240);                               // the column the join adds
table(760,380,'joined',['id','city','amount'],[['B1','Hue','900'],['B2','Hanoi','400'],['B3','Hue','600']],[110,130,150]);
arrow([[670,250],[760,280],[850,295]]);
arrow([[510,780],[660,720],[745,570]]);
text('merge on listing_id',350,490,44);
rect(1290,200,290,240); text('Hue',1435,260,48); text('900',1435,335,44); text('600',1435,400,44);
rect(1290,640,290,170); text('Hanoi',1435,705,48); text('400',1435,775,44);
arrow([[1165,420],[1220,330],[1280,310]]);
arrow([[1165,500],[1210,660],[1280,720]]);
text('groupby city',1200,150,44,'middle');
table(1620,460,'result',['city','stays','revenue'],[['Hanoi','1','400'],['Hue','2','1500']],[130,110,130]);
arrow([[1590,260],[1800,280],[1880,355]],{stroke:BLUE});
arrow([[1590,725],[1700,710],[1760,635]]);
text('count, sum',1790,220,44,'middle',BLUE);
text('one row per group',1600,1000,52);
signature();
