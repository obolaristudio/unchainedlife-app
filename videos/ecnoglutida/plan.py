# -*- coding: utf-8 -*-
T = 88.0
SERIE = "PEPTIDEOS · ECNOGLUTIDA"
REP = {"Echinoblutida.":"ecnoglutida.","Echinoblutida":"ecnoglutida","GLP1":"GLP-1","GLP1,":"GLP-1,",
 "ozenpik.":"Ozempic.","ozenpik":"Ozempic","NMTA,":"NMPA,","NMTA":"NMPA","Cywind.":"Sciwind.",
 "Cywind":"Sciwind","Hangzhou,":"Hangzhou,","Slimmer,":"SLIMMER,"}
SCENES = [
 (0.0,3.2,"31089",2,0.5),(3.2,6.2,"13312",1,0.5),(6.2,8.5,"28616",2,0.5),
 (8.5,12.0,"47048",2,0.5),(12.0,15.8,"41350",2,0.5),(15.8,18.8,"26087",2,0.5),
 (18.8,21.9,"26096",2,0.5),(21.9,24.7,"33328",2,0.5),(24.7,28.3,"34447",2,0.5),
 (28.3,31.9,"50401",2,0.5),(31.9,35.1,"19361",1,0.5),(35.1,39.1,"31042",2,0.5),
 (39.1,43.0,"21321",2,0.5),(43.0,46.5,"31941",2,0.5),(46.5,50.5,"3375",2,0.5),
 (50.5,54.5,"42111",1,0.5),(54.5,58.5,"31010",2,0.5),(58.5,62.4,"11433",2,0.5),
 (62.4,65.6,"41209",2,0.5),(65.6,67.9,"25496",2,0.5),(67.9,71.5,"28609",2,0.5),
 (71.5,75.1,"7678",2,0.5),(75.1,77.0,"49327",1,0.5),(77.0,81.2,"20806",2,0.5),
 (81.2,85.5,"52038",2,0.5),(85.5,88.0,"26299",2,0.5),
]
FLASHES = [6.2,15.8,24.7,31.9,39.1,50.5,62.4,75.1,81.2]
HEADS = [
 (0.3,6.0,"A caneta que a\nChina aprovou","NOTÍCIA"),
 (6.3,15.6,"Ecnoglutida:\nparente do GLP-1","O QUE É"),
 (15.9,24.5,"O recado do\nintestino","COMO AGE"),
 (24.8,31.8,"Um botão só,\ndentro da célula","MECANISMO"),
 (32.1,39.0,"Nasceu em\nHangzhou","DE ONDE VEIO"),
 (39.3,50.3,"Estudo SLIMMER","FASE 3"),
 (50.7,62.3,"Aprovada\nna China","NMPA · 2026"),
 (62.6,67.8,"E no resto\ndo mundo","STATUS REGULATÓRIO"),
 (68.0,74.9,"O que ainda\nfalta saber","LIMITE DOS ESTUDOS"),
 (75.2,81.0,"A China chegou\nprimeiro","O DETALHE"),
 (81.4,88.0,"Converse com\no seu médico","CONTEÚDO EDUCATIVO"),
]
PILLS = [
 (43.3,50.3,"15,4% do peso em 48 semanas","Pill",700),
 (50.9,56.0,"jan/2026 · diabetes tipo 2","Pill",700),
 (56.4,62.3,"mar/2026 · controle do peso","Pill",700),
 (62.8,65.5,"EUA · FDA: ainda não aprovou","Pill",700),
 (65.9,67.8,"BRASIL · ANVISA: sem registro","Pill",700),
 (68.2,74.9,"estudos feitos com adultos chineses","Pill",700),
 (85.7,88.0,"Comenta aqui ↓","Pill",760),
]
CUES = [(0.1,"hit"),(3.2,"whoosh"),(6.2,"hit"),(12.0,"whoosh2"),(15.8,"whoosh"),(21.9,"pop"),
 (24.7,"whoosh2"),(28.3,"pop"),(31.9,"whoosh"),(35.1,"ding"),(39.1,"whoosh2"),(43.0,"hit"),
 (46.5,"pop"),(50.5,"swell"),(54.5,"ding"),(58.5,"pop"),(62.4,"whoosh"),(67.9,"whoosh2"),
 (75.1,"hit"),(77.0,"swell"),(81.2,"whoosh"),(85.5,"pop")]

MERGES = [
 (["15",",4","%"],"15,4%"),
 (["GLP","1"],"GLP-1"),(["GLP","1,"],"GLP-1,"),
]
