# -*- coding: utf-8 -*-
T = 92.0
SERIE = "PEPTIDEOS · CAGRILINTIDA"
REP = {"Ozenpik":"Ozempic","ozenpik":"Ozempic","monjaro.":"Mounjaro.","monjaro":"Mounjaro",
 "Cagri":"Cagri","Lintida,":"lintida,","Lintida":"lintida","Amelina.":"amilina.","Amelina":"amilina",
 "a Amelina":"a amilina","Sema":"Sema","Glutida,":"glutida,","Tirzepatida,":"tirzepatida,",
 "Tirzepatida.":"tirzepatida.","Tirzepatida":"tirzepatida","Anvisa":"Anvisa","FDA":"FDA"}
SCENES = [
 (0.0,3.0,"4750",2,0.5),(3.0,5.4,"23688",3,0.5),(5.4,7.4,"48305",1,0.5),
 (7.4,10.8,"23032",2,0.5),(10.8,14.2,"4711",2,0.5),(14.2,16.6,"26085",3,0.5),
 (16.6,19.1,"4707",2,0.5),(19.1,21.6,"26097",2,0.5),(21.6,25.9,"23046",3,0.5),
 (25.9,28.0,"4326",1,0.5),(28.0,32.3,"44809",2,0.5),(32.3,33.6,"24585",2,0.5),
 (33.6,37.0,"35377",1,0.5),(37.0,40.1,"42012",2,0.5),(40.1,41.8,"23987",2,0.5),
 (41.8,45.5,"17603",2,0.5),(45.5,49.1,"23069",2,0.5),(49.1,51.0,"4326",6,0.5),
 (51.0,54.2,"42012",8,0.5),(54.2,57.3,"24800",2,0.5),(57.3,59.7,"4766",2,0.5),
 (59.7,63.0,"6255",3,0.5),(63.0,67.0,"4554",2,0.5),(67.0,71.8,"4169",2,0.5),
 (71.8,75.0,"29028",3,0.5),(75.0,79.5,"4080",2,0.5),(79.5,85.0,"4369",2,0.5),
 (85.0,89.4,"4818",2,0.5),(89.4,92.0,"36934",2,0.5),
]
FLASHES = [5.4,25.9,33.6,41.8,51.0,54.2,67.0,75.0,85.0]
HEADS = [
 (0.3,7.2,"O duelo das\ncanetas","NOVO NORDISK x LILLY"),
 (7.6,14.0,"Cagrilintida:\ncópia da amilina","O QUE É"),
 (14.4,25.8,"O freio de mão\nda refeição","COMO AGE"),
 (26.1,32.2,"A natural dura\nminutos","DURAÇÃO"),
 (33.8,41.6,"CagriSema\n= 2 peptídeos","A APOSTA"),
 (42.0,50.6,"84 semanas\nde estudo","REDEFINE 4"),
 (51.2,57.2,"O resultado","CAGRISEMA x TIRZEPATIDA"),
 (57.5,66.8,"\"Não alcançou o\nobjetivo principal\"","NOVO NORDISK, 23/02/2026"),
 (67.2,74.8,"Onde está hoje","STATUS REGULATÓRIO"),
 (75.2,84.8,"Descoberta\nem 1987","A PARTE CURIOSA"),
 (85.2,92.0,"Converse com\no seu médico","CONTEÚDO EDUCATIVO"),
]
PILLS = [
 (51.4,57.2,"CAGRISEMA   23,0%","Pill",700),
 (54.4,57.2,"TIRZEPATIDA   25,5%","Pill",790),
 (67.4,71.7,"EUA · FDA: pedido entregue em dez/2025","Pill",700),
 (72.1,74.9,"BRASIL · ANVISA: sem registro","Pill",700),
 (63.2,66.8,"média de grupo, não resultado individual","Pill",700),
 (89.6,92.0,"Comenta aqui ↓","Pill",760),
]
CUES = [(0.1,"hit"),(3.0,"whoosh"),(5.4,"hit"),(7.4,"whoosh2"),(14.2,"whoosh"),(19.1,"pop"),
 (25.9,"whoosh2"),(28.0,"pop"),(33.6,"whoosh"),(41.8,"whoosh2"),(49.1,"ding"),(51.0,"hit"),
 (54.2,"pop"),(57.3,"swell"),(59.7,"hit"),(67.0,"whoosh"),(71.8,"pop"),(75.0,"swell"),
 (79.5,"ding"),(85.0,"whoosh2"),(89.4,"pop")]

MERGES = [
 (["Cagri","Lintida,"],"cagrilintida,"),(["Cagri","Lintida"],"cagrilintida"),
 (["Cagri","Sema."],"CagriSema."),(["Cagri","Sema,"],"CagriSema,"),(["Cagri","Sema"],"CagriSema"),
 (["Sema","Glutida,"],"semaglutida,"),(["Sema","Glutida"],"semaglutida"),
 (["23","%"],"23%"),(["25",",5","%"],"25,5%"),
]
