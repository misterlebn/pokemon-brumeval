/* ================= V00.16 : des niveaux fixes et arrondis, choisis par Nolan. Le meilleur Pokemon de chaque equipe est au-dessus des autres =================
   Mortimer 30 (33), Jeannine 33 (36), Drascore 38 ; Jasmine 40 (43), Inezia 43 (46), Leviator 48 ; Auguste 50 (54), Bardane 53 (56), Maganon 58 ;
   Fredo 61 (65), Sandra 63 (66), Mammochon 68, Suicune 70 ; Peter 68 (71), Carolina 68 (72), Dialga et Palkia 75.
   Legendaires mineurs : 25, 40, 50, 60, 70 selon la region. Majeurs : 75 a 80, Arceus 90. */
const nivT=(k,T)=>Math.max(...T.map(t=>t[1])),nivS=(sp,lv)=>lv;
