// size: 2000x1100
// out: images/stage7/http_requests/01_request_and_answer.png
// Reader gets: a request goes to the server, and a status code with a JSON body comes back, also when the thing is missing.
rect(60,200,380,760); text('your script',250,150,54);
rect(1560,200,380,760); text('practice API',1750,150,54);
text('port 8642',1750,260,40,'middle',GREY);
highlight(770,375,120,75);
arrow([[455,280],[1000,265],[1545,280]]);
text('GET /listings/L01',1000,240,46);
arrow([[1545,465],[1000,480],[455,465]],{stroke:BLUE});
text('200',830,430,56); text('the answer',910,430,44,'start',GREY);
lines(['{"listing_id": "L01",',' "city": "Hanoi",',' "price_vnd": 1220000, ...}'],680,540,38,52);
arrow([[455,780],[1000,765],[1545,780]]);
text('GET /listings/L99',1000,740,46);
arrow([[1545,890],[1000,905],[455,890]]);
text('404',820,865,56); text('not found',900,865,44,'start',GREY);
text('{"error": "no listing L99"}',1000,975,38);
signature();
