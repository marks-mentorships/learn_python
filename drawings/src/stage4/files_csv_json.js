// size: 2000x1200
// out: images/stage4/files_csv_json/01_three_forms.png
// Reader gets: CSV and JSON both become a dictionary, but CSV gives the text '3' and JSON gives the number 3.
text('one booking, three forms',1000,90,70);
text('a CSV line',480,215,50);
rect(80,250,800,230);
lines(['booking_id,nights','B0001,3'],130,335,44,85);
text('every value is text',480,545,42,'middle',GREY);

text('a JSON object',1520,215,50);
rect(1120,250,800,230);
lines(['{"booking_id": "B0001",',' "nights": 3}'],1170,335,44,85);
text('3 has no quotes: a number',1520,545,42,'middle',GREY);

arrow([[480,580],[500,660],[480,735]]); text('csv.DictReader',520,670,40,'start');
arrow([[1520,580],[1540,660],[1520,735]]); text('json.load',1560,670,40,'start');

highlight(285,882,70,75);
rect(80,760,800,230); rect(1120,760,800,230);
lines(["{'booking_id': 'B0001',"," 'nights': '3'}"],130,845,44,85);
lines(["{'booking_id': 'B0001',"," 'nights': 3}"],1170,845,44,85);
text('a Python dictionary',480,1055,46); text('a Python dictionary',1520,1055,46);
text('text, not a number',650,935,42,'middle',BLUE); arrow([[470,925],[420,935],[375,920]],{stroke:BLUE});
signature();
