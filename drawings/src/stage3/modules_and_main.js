// size: 2000x1150
// out: images/stage3/modules_and_main/01_run_or_import.png
// Reader gets: the main block runs when you start the file, not when another file imports it.
highlight(1030,930,890,90);
frame(60,60,920,450,'editor','price_report.py');
lines(['from price_tools import ...','def price_line(...):'],100,200,40,62);
rect(85,310,870,170,{strokeWidth:2.4});
lines(['if __name__ == "__main__":','    print(price_line(...))'],100,375,40,60);
frame(1180,60,760,450,'editor','price_tools.py');
lines(['def to_usd(...):','def format_vnd(...):'],1220,200,40,62);
arrow([[1180,300],[1040,240],[880,195]]);
text('import',1070,205,44);
text('python price_report.py',490,620,46);
rect(170,670,640,110); text('import and def',490,742,44);
rect(170,800,640,110); text('main block',490,872,44);
text('both run',490,990,52);
text('a test imports price_report',1475,620,46);
rect(1155,670,640,110); text('import and def',1475,742,44);
rect(1155,800,640,110,{stroke:'#aaa'}); text('main block',1475,872,44,'middle','#aaa');
text('main block stays grey: skipped',1475,990,48);
signature();
