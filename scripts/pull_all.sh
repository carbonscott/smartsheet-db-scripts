#!/bin/bash
# Pull all closeout data from Smartsheet
#
# This script pulls all 387 closeout sheets discovered via discover.py
# Generated: 2026-01-12
#
# Usage:
#   source env.sh && bash scripts/pull_all.sh
#
# The script uses sheet IDs directly to avoid issues with inconsistent
# sheet naming patterns across different instruments.

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# Source env.sh if SMARTSHEET_DATA_DIR is not already set
if [[ -z "$SMARTSHEET_DATA_DIR" ]]; then
    source "$PROJECT_DIR/env.sh"
fi

cd "$PROJECT_DIR"

DB_PATH="$SMARTSHEET_DATA_DIR/closeout_notes.db"

echo "============================================================"
echo "Pulling all closeout data from Smartsheet"
echo "============================================================"
echo ""

# All closeout sheet IDs discovered via scripts/discover.py
# Total: 387 sheets
SHEET_IDS=(
    # ChemRIXS
    3497597701777284   # ChemRIXS - LX85 - Experiment Closeout
    7272014961502084   # ChemRIXS - X-10037 - Experiment Closeout
    168246428100484    # ChemRIXS - X-10038 - Experiment Closeout
    8218715342458756   # Experiment Closeout ChemRIXS L-10329 Young
    8325230531399556   # Experiment Closeout ChemRIXS L-10379 Nibbering
    8332342997241732   # Experiment Closeout ChemRIXS L-10436 Khalil
    5790340833300356   # Experiment Closeout ChemRIXS L-10439 Gaffney
    4340531672862596   # Experiment Closeout ChemRIXS X-10117 Wolf
    5808036098559876   # Experiment Closeout ChemRIXS X-10169 Kunnus
    6019142331092868   # Experiment Closeout ChemRIXS X-10178 Kunnus

    # CXI
    1295542199314308   # CXI - L-10027 - Experiment Closeout
    6924187035035524   # CXI - L-10053 - Experiment Closeout
    2366986215810948   # CXI - L-10060 - Experiment Closeout
    5362820394051460   # CXI - L-10135 - Experiment Closeout
    7348637178062724   # CXI - LU88 - Experiment Closeout
    1684777905481604   # CXI - LV36 - Experiment Closeout
    4588764208097156   # CXI - LX74 - Experiment Closeout
    8939974100838276   # CXI - LX84 - Experiment Closeout
    2019579196139396   # CXI - LY13 - Experiment Closeout
    7462711509444484   # CXI - LY31 - Experiment Closeout
    6030223952111492   # CXI - LY59 - Experiment Closeout
    7991787055802244   # CXI - X-10000 - Experiment Closeout
    7627049843091332   # CXI - X-10001 - Experiment Closeout
    6254279511041924   # CXI - X-10039 - Experiment Closeout
    8367073868599172   # Experiment Closeout CXI L-10027 Weik
    6222036338691972   # Experiment Closeout CXI L-10053 Pollack
    7234820530720644   # Experiment Closeout CXI L-10147 Stan
    6721147760496516   # Experiment Closeout CXI L-10150 Weber
    1593970505240452   # Experiment Closeout CXI L-10156 Standfuss
    301338269273988    # Experiment Closeout CXI L-10163 Halavanau
    8174769237086084   # Experiment Closeout CXI L-10187 Weibel
    7753587564171140   # Experiment Closeout CXI L-10253 Gabalski
    6582092284514180   # Experiment Closeout CXI L-10340 Weber
    6282677229408132   # Experiment Closeout CXI L-10350 Forbes
    1146480458944388   # Experiment Closeout CXI L-10376 Minitti
    3476899648982916   # Experiment Closeout CXI L-10384 Heald
    1093102605389700   # Experiment Closeout CXI LU88 Zhang
    8378895464091524   # Experiment Closeout CXI LX74 Centurion
    6846078154395524   # Experiment Closeout CXI LY31 Kuschel
    48360400572292     # Experiment Closeout CXI X-10143 Cheng
    12029272215428     # Experiment Closeout CXI X-10171 Liang
    5508865856589700   # Experiment Closeout CXI X-10180 Liang

    # MEC
    7393064319772548   # MEC - L-10008 - Experiment Closeout
    1235146369197956   # MEC - L-10011 - Experiment Closeout
    8951381533976452   # MEC - L-10020 - Experiment Closeout
    1420826395338628   # MEC - L-10034 - Experiment Closeout
    8193955461392260   # MEC - L-10055 - Experiment Closeout
    1651311520311172   # MEC - L-10075 - Experiment Closeout
    7223254197790596   # MEC - L-10110 - Experiment Closeout
    6626526474069892   # MEC - X-10025 - Experiment Closeout
    6937080526858116   # MEC - X-10040 - Experiment Closeout
    6603809841172356   # Experiment Closeout MEC L-10034 Gregori
    6377924424847236   # Experiment Closeout MEC L-10055 Singh
    3103386710790020   # Experiment Closeout MEC L-10165 Willey
    2707574524694404   # Experiment Closeout MEC L-10177 McBride
    6767428713271172   # Experiment Closeout MEC L-10199 McGuire
    8270028579229572   # Experiment Closeout MEC L-10288 Mao
    267871884103556    # Experiment Closeout MEC L-10361 Valdivia
    7691946193538948   # Experiment Closeout MEC L-10367 Pandolfi
    1709331628117892   # Experiment Closeout MEC L-10383 Lee
    407647299784580    # Experiment Closeout MEC L-10388 Kluge
    4382789856087940   # Experiment Closeout MEC L-10400 Hutchinson
    7145037942968196   # Experiment Closeout MEC L-10425 Martin
    56318974971780     # Experiment Closeout MEC L-10462 Clarke
    7127106454507396   # Experiment Closeout MEC L-10482 Singh
    5967052967726980   # Experiment Closeout MEC L-10484 Mao
    1853226995371908   # Experiment Closeout MEC X-10112 Galtier
    6659400286556036   # Experiment Closeout MEC X-10115 Galtier
    4384134180851588   # Experiment Closeout MEC X-10129 Nagler
    2069524765429636   # Experiment Closeout MEC X-10174 Galtier
    969910058438532    # Experiment Closeout MEC X-10184 Galtier

    # MFX
    7709723668572036   # MFX - L-10002 - Experiment Closeout
    5738539838138244   # MFX - L-10015 - Experiment Closeout
    2641971496937348   # MFX - L-10057 - Experiment Closeout
    2451068790564740   # MFX - L-10080 - Experiment Closeout
    7219712997255044   # MFX - L-10100 - Experiment Closeout
    8229895747725188   # MFX - L-10127 - Experiment Closeout
    5757330320058244   # MFX - L-10136 - Experiment Closeout
    1526585670035332   # MFX - L-10137 - Experiment Closeout
    4929436719048580   # MFX - L-10140 - Experiment Closeout
    8331604868261764   # MFX - LU75 - Experiment Closeout
    3093114861709188   # MFX - P224 - Experiment Closeout
    4817423971968900   # MFX - P231 - Experiment Closeout
    5520011902117764   # MFX - X-10015 - Experiment Closeout
    541891402983300    # MFX - X-10016 - Experiment Closeout
    20529617889156     # MFX - X-10019 - Experiment Closeout
    5695796323608452   # MFX - X-10029 - Experiment Closeout
    6776882541684612   # MFX - X-10041 - Experiment Closeout
    3177906106066820   # MFX - X-10041 - Experiment Closeout (duplicate)
    4676686483613572   # MFX - X-10050 - Experiment Closeout
    198941102526340    # Experiment Closeout MFX L-10152 Follmer
    4618891556769668   # Experiment Closeout MFX L-10155 Schofield
    6229160716357508   # Experiment Closeout MFX L-10275 Branden
    2811509558169476   # Experiment Closeout MFX L-10279 Laible
    5898903433990020   # Experiment Closeout MFX L-10283 Paley
    5058734057279364   # Experiment Closeout MFX L-10297 Kern
    6626055569756036   # Experiment Closeout MFX L-10332 Kern
    1850167900721028   # Experiment Closeout MFX L-10353 Yano
    1603950310543236   # Experiment Closeout MFX L-10387 Fromme
    4805758235398020   # Experiment Closeout MFX L-10389 Guenther
    1921709170970500   # Experiment Closeout MFX L-10398 Aleksich
    4841286204870532   # Experiment Closeout MFX L-10451 Rousseau
    8324092365066116   # Experiment Closeout MFX L-10477 Araujo
    6274211848867716   # Experiment Closeout MFX P-10033 Paley
    5221319679364996   # Experiment Closeout MFX X-10059 Hansson
    5365089146195844   # Experiment Closeout MFX X-10105 Gee
    6089419693969284   # Experiment Closeout MFX X-10106 Gee
    8526011662552964   # Experiment Closeout MFX X-10131 Hansson
    4665020747042692   # Experiment Closeout MFX X-10132 Hansson
    7233793442140036   # Experiment Closeout MFX X-10136 Dehe
    7902257857122180   # Experiment Closeout MFX X-10172 Gee
    5264087080456068   # Experiment Closeout MFX X-10182 Gee

    # TMO
    3136476851529604   # TMO - X-10042 - Experiment Closeout
    6670701754797956   # Experiment Closeout TMO L-10343 Calegari
    6600144032059268   # Experiment Closeout TMO L-10345 Simon
    6837346485882756   # Experiment Closeout TMO L-10368 Guehr
    1849794238566276   # Experiment Closeout TMO L-10396 Ullrich
    3327602290806660   # Experiment Closeout TMO L-10437 Driver
    178467844870020    # Experiment Closeout TMO L-10450 Green
    1033127682068356   # Experiment Closeout TMO L-10458 Summers
    6071914594258820   # Experiment Closeout TMO L-10470 Rudenko
    8737938233839492   # Experiment Closeout TMO X-10093 Cryan
    1745752950787972   # Experiment Closeout TMO X-10096 Cryan
    830237721972612    # Experiment Closeout TMO X-10168 Cryan
    1181355593387908   # Experiment Closeout TMO X-10177 Cryan
    483552014585732    # Experiment Closeout TMO X-10190 Heimann

    # TXI
    6570359264333700   # Experiment Closeout TXI Proprietary
    7401619289231236   # Experiment Closeout TXI X-10176 Aquila
    7655073899302788   # Experiment Closeout TXI X-10186 Aquila

    # UED
    3570167616694148   # UED - U099 - Experiment Closeout
    7639354924394372   # UED - U100 - Experiment Closeout
    4209187883378564   # UED - U101 - Experiment Closeout
    6371995974690692   # UED - U102 - Experiment Closeout
    5943804915148676   # UED - U103 - Experiment Closeout
    8292022449661828   # UED - U108 - Experiment Closeout
    4859789529376644   # UED - U110 - Experiment Closeout
    6724105983551364   # UED - U112 - Experiment Closeout
    4852196027197316   # UED - U113 - Experiment Closeout
    1024692971693956   # UED - U114 - Experiment Closeout
    8974265119729540   # UED - U115 - Experiment Closeout
    602025240094596    # UED - U116 - Experiment Closeout
    4331371113015172   # UED - U119 - Experiment Closeout
    6466485255202692   # UED - U120 - Experiment Closeout
    3820295774594948   # UED - U122 - Experiment Closeout
    1470583591462788   # UED - U124 - Experiment Closeout
    91327253401476     # Experiment Closeout UED 1008046 Reid
    3434156134453124   # Experiment Closeout UED 1008047 Mo
    7937755761823620   # Experiment Closeout UED 1008048 Lin
    8640648634650500   # Experiment Closeout UED 1008049 Liu

    # XCS
    1306167948404612   # XCS - L-10025 - Experiment Closeout
    1024040136664964   # XCS - L-10040 - Experiment Closeout
    540461178873732    # XCS - L-10046 - Experiment Closeout
    2873045032429444   # XCS - L-10048 - Experiment Closeout
    6274682753181572   # XCS - L-10082 - Experiment Closeout
    5758747659265924   # XCS - L-10086 - Experiment Closeout
    7938761389565828   # XCS - X-10004 - Experiment Closeout
    772335725766532    # XCS - X-10011 - Experiment Closeout
    4473349846919044   # XCS - X-10035 - Experiment Closeout
    4671562587629444   # XCS - X-10043 - Experiment Closeout
    962673643939716    # XCS - X-10048 - Experiment Closeout
    6735453287147396   # XCS - X-10051 - Experiment Closeout
    6730567143870340   # Experiment Closeout XCS L-10082 Shen
    8304247556755332   # Experiment Closeout XCS L-10120 Ryland
    5385871045906308   # Experiment Closeout XCS L-10183 Cordones-Hahn
    6454111754997636   # Experiment Closeout XCS L-10208 Burgos
    6416146660020100   # Experiment Closeout XCS L-10238 Kahraman
    7067642632294276   # Experiment Closeout XCS L-10240 Hua
    3643010852016004   # Experiment Closeout XCS L-10264 Gopalan
    2368461086871428   # Experiment Closeout XCS L-10269 Powers-Riggs
    7726232917462916   # Experiment Closeout XCS L-10284 Sirica
    6529006488735620   # Experiment Closeout XCS L-10296 Kim
    2449285773741956   # Experiment Closeout XCS L-10351 Mara
    3496278541422468   # Experiment Closeout XCS L-10362 Mitterer
    8667384806068100   # Experiment Closeout XCS L-10410 Cao
    6318312573063044   # Experiment Closeout XCS L-10416 Pal
    1842436959588228   # Experiment Closeout XCS L-10433 Teitelbaum
    2025436926136196   # Experiment Closeout XCS L-10459 Rao
    3705752686382980   # Experiment Closeout XCS L-10490 Follmer
    4444675188412292   # Experiment Closeout XCS X-10004 Lim
    7780559962984324   # Experiment Closeout XCS X-10035 Turner
    6670323797675908   # Experiment Closeout XCS X-10088 Wu
    1871500202168196   # Experiment Closeout XCS X-10102 Chollet
    5537704200589188   # Experiment Closeout XCS X-10103 Chollet
    504434387799940    # Experiment Closeout XCS X-10151 Seaberg
    3045035670982532   # Experiment Closeout XCS X-10164 Prinz
    1525708891312004   # Experiment Closeout XCS X-10167 Turner
    8500117304725380   # Experiment Closeout XCS X-10173 Chollet
    7867387017645956   # Experiment Closeout XCS X-10183 Chollet

    # XPP
    5485927041656708   # XPP - L-10010 - Experiment Closeout
    8415981648275332   # XPP - L-10024 - Experiment Closeout
    1235489966581636   # XPP - L-10068 - Experiment Closeout
    2134757334116228   # XPP - L-10079 - Experiment Closeout
    3063840364619652   # XPP - L-10091 - Experiment Closeout
    960435965978500    # XPP - L-10128 - Experiment Closeout
    2248689931577220   # XPP - LX91 - Experiment Closeout
    2395955770222468   # XPP - LX92 - Experiment Closeout
    6928967333635972   # XPP - LY21 - Experiment Closeout
    4351372775712644   # XPP - X-10006 - Experiment Closeout
    2502127361779588   # XPP - X-10008 - Experiment Closeout
    506170159982468    # XPP - X-10032 - Experiment Closeout
    7990099133654916   # XPP - X-10033 - Experiment Closeout
    4260933649360772   # XPP - X-10036 - Experiment Closeout
    2916774241953668   # XPP - X-10044 - Experiment Closeout
    7813447128770436   # XPP - X-10049 - Experiment Closeout
    1315043048116100   # Experiment Closeout XPP L- 10154 Wen
    2511116122935172   # Experiment Closeout XPP L-10023 Scheller
    3414913896632196   # Experiment Closeout XPP L-10154 Dean
    3520916285771652   # Experiment Closeout XPP L-10169 Ihme
    6003754323103620   # Experiment Closeout XPP L-10181 Shi
    462287726923652    # Experiment Closeout XPP L-10197 Porter
    1506220644978564   # Experiment Closeout XPP L-10206 Wei
    6866693145972612   # Experiment Closeout XPP L-10212 Trigo
    2635810285244292   # Experiment Closeout XPP L-10239 Kim
    2720691203821444   # Experiment Closeout XPP L-10245 Singer
    6679888241053572   # Experiment Closeout XPP L-10267 Gleason
    4595309132861316   # Experiment Closeout XPP L-10271 Chen
    8358967499509636   # Experiment Closeout XPP L-10294 Cao
    3592351377215364   # Experiment Closeout XPP L-10310 Disa
    2800420825026436   # Experiment Closeout XPP L-10336 Staub
    5149016316661636   # Experiment Closeout XPP L-10360 Strucka
    5325865890041732   # Experiment Closeout XPP L-10366 Inoue
    6908007287836548   # Experiment Closeout XPP L-10454 Gopalan
    8631564778819460   # Experiment Closeout XPP L-10469 Singer
    6997273888116612   # Experiment Closeout XPP L-10483 Singer
    6326833788178308   # Experiment Closeout XPP L-10485 Ornelas-Skarin
    2108469482049412   # Experiment Closeout XPP X-10053 Aquila
    1736935382929284   # Experiment Closeout XPP X-10155 Sun
    4630871462072196   # Experiment Closeout XPP X-10161 Porter
    329560499376004    # Experiment Closeout XPP X-10164 Prinz
    5922488387063684   # Experiment Closeout XPP X-10170 Sato
    7910886446419844   # Experiment Closeout XPP X-10179 Sato

    # qRIXS
    8113608902791044   # Experiment Closeout qRIXS X-10175 Dakovski
    548865824477060    # Experiment Closeout qRIXS X-10185 Dakovski
    8457098912288644   # Experiment Closeout qRIXS X-10187 Dakovski

    # Generic / Other (no clear instrument prefix)
    2309030950162308   # Experiment Closeout
    233356746772356    # Experiment Closeout
    6159776740233092   # Experiment Closeout
    3387570759094148   # Experiment Closeout
    7597119514824580   # Experiment Closeout 1008184 Dean
    355258119180164    # Experiment Closeout 1008191 Bucksbaum
    8399379677269892   # Experiment Closeout 1008236 Yong
    2712688358543236   # Experiment Closeout 1008275 Powers-Riggs
    8815003662503812   # Experiment Closeout 1008276 Cryan
    518624179605380    # Experiment Closeout 1008306 Cheng
    7339790849494916   # Experiment Closeout 1008339 Jahnke
    5429083374571396   # Experiment Closeout 1008362 Ofori-Okai
    4315329635241860   # Experiment Closeout 1008365 Chen
    1113953891471236   # Experiment Closeout 1008367 Castellano
    7015893401816964   # Experiment Closeout 1008369 Gaffney
    5549920668831620   # Experiment Closeout 1008376 Schmitt
    8325624888250244   # Experiment Closeout 1008445 Cordones
    7853328809545604   # Experiment Closeout 1008449 Xavier
    3725806719160196   # Experiment Closeout 1008454 Rocca
    5478412152950660   # Experiment Closeout 1008455 Ros
    3402299581878148   # Experiment Closeout 1008458 Marangos
    8111891746344836   # Experiment Closeout 1008469 Cao
    7516684977917828   # Experiment Closeout 1008480 Seo
    4379421821587332   # Experiment Closeout 1008487 Orville
    2662480190852996   # Experiment Closeout 1008500 Guehr
    1773566378856324   # Experiment Closeout 1008519 Mitrano
    166093263949700    # Experiment Closeout 1008522 Bradforth
    6850642924490628   # Experiment Closeout 1008534 Dauskardt
    2090734144409476   # Experiment Closeout 1008539 Galtier
    3822998613086084   # Experiment Closeout 1008543 Coslovich
    2116332149493636   # Experiment Closeout 1008543 Coslovich
    8432483674574724   # Experiment Closeout 1008543 Coslovich
    1996390892785540   # Experiment Closeout 1008548 Natan
    6488779044900740   # Experiment Closeout 1008556 Ihme
    515999954587524    # Experiment Closeout 1008595 Lindenberg
    4342120030621572   # Experiment Closeout 1008603 Hartley
    3965455693729668   # Experiment Closeout 1008615 Alonso-Mori
    4820222905110404   # Experiment Closeout 1008616 Zhang
    1689283551252356   # Experiment Closeout 1008628 Kushel
    797474931298180    # Experiment Closeout 1008643 Follmer
    4092077235195780   # Experiment Closeout 1008647 Kern
    4878498631995268   # Experiment Closeout 1008652 Gopalan
    5247638186184580   # Experiment Closeout 1008672 Picon
    3253521914744708   # Experiment Closeout 1008879 Gee
    2529172995919748   # Experiment Closeout 1008901 Hansson
    3416074298019716   # Experiment Closeout 1008942 Dehe
    5066983271780228   # Experiment Closeout 1008951 Driver
    8546065695330180   # Experiment Closeout 1008953 Tiwari
    5168365974802308   # Experiment Closeout 1008954 Aquila
    7445454555926404   # Experiment Closeout 1008961 Czapla
    6319554649083780   # Experiment Closeout 1008964 Lee
    5759858670260100   # Experiment Closeout 1008968 Galtier
    4982904991993732   # Experiment Closeout 1009017 Gate
    1565382334697348   # Experiment Closeout 1010804 Yano
    4516916609634180   # Experiment Closeout 1010805 Follmer
    6663934728687492   # Experiment Closeout 1011629 Sawada
    482403115028356    # Experiment Closeout 1011686 Weber
    8819179449700228   # Experiment Closeout 1011855 Cadranel
    7460943286980484   # Experiment Closeout 1012048 Simon
    549563518635908    # Experiment Closeout 1012049 Centurion
    8322749949759364   # Experiment Closeout 1012095 Gericke
    4908216522592132   # Experiment Closeout 1012110 Lane
    6475952667185028   # Experiment Closeout 1012124 Oberthuer
    9007028434325380   # Experiment Closeout 1012141 Lee
    3236791411756932   # Experiment Closeout 1012159 Wolf
    5865715123834756   # Experiment Closeout 1012169 Martin
    8855562117664644   # Experiment Closeout 1012203 Dean
    5772093426716548   # Experiment Closeout 1012212 Reid
    360365914279812    # Experiment Closeout 1012310 Centurion
    7274292598230916   # Experiment Closeout 1012318 Khalil
    2362645307936644   # Experiment Closeout 1012343 Poullain
    4808161031573380   # Experiment Closeout 1012351 Descamps
    7850514000596868   # Experiment Closeout 1012354 van Thor
    3507503200423812   # Experiment Closeout 1012358 Worner
    846453132971908    # Experiment Closeout 1012359 Young
    1280536820535172   # Experiment Closeout 1012372 Chen
    7007160597696388   # Experiment Closeout 1012375 Nibbering
    7796599276130180   # Experiment Closeout 1012390 Cao
    7945398418100100   # Experiment Closeout 1012467 Ragsdale
    3582536279084932   # Experiment Closeout 1012471 Slaughter
    482596388556676    # Experiment Closeout 1012473 Pandolfi
    8421276432420740   # Experiment Closeout 1012517 Teitelbaum
    6493619948048260   # Experiment Closeout 1012581 Aquila
    2245409880625028   # Experiment Closeout 1012598 Gaffney
    8363805542141828   # Experiment Closeout 1012602 Gopalan
    6021820005175172   # Experiment Closeout 1012611 Ornelas-Skarin
    6407473708617604   # Experiment Closeout 1012616 Gee
    7897406453534596   # Experiment Closeout 1012622 Mo
    106722325647236    # Experiment Closeout 1012624 Bhowmick
    1742164267585412   # Experiment Closeout 1012627 Follmer
    5925050097028996   # Experiment Closeout 1012641 Rittle
    7069255087378308   # Experiment Closeout 1012651 van Kuiken
    7742590062382980   # Experiment Closeout 1012656 Smith
    817212995620740    # Experiment Closeout 1012690 Bowman
    5601737843888004   # Experiment Closeout 1012692 Cryan
    6586350506561412   # Experiment Closeout 1012693 Koutmos
    7354565536993156   # Experiment Closeout 1012695 Yano
    6713945394990980   # Experiment Closeout 1012696 McGuire
    2079727222214532   # Experiment Closeout 1012707 Kern
    4115898135695236   # Experiment Closeout 1012714 Corea-Baena
    2695586877755268   # Experiment Closeout 1013312 Khalil
    2541962595880836   # Experiment Closeout 1013377 Khaghani
    5548458774581124   # Experiment Closeout 1013389 Gee
    31680589942660     # Experiment Closeout 1013391 Gee
    1012045529960324   # Experiment Closeout 1013393 Gee
    1337934830587780   # Experiment Closeout 1013411 Chollet
    2467509014843268   # Experiment Closeout 1013414 Chollet
    3537675345678212   # Experiment Closeout 1013422 Galtier
    2265875399790468   # Experiment Closeout 1013423 Galtier
    5030013205172100   # Experiment Closeout 1013424 Galtier
    1559288787980164   # Experiment Closeout 1013434 Batyuk
    4741752180133764   # Experiment Closeout 1013436 Sun
    5031911647825796   # Experiment Closeout 1013445 Gee
    3661172768198532   # Experiment Closeout 1013448 Heimann
    4567135989747588   # Experiment Closeout 1013457 Kunnus
    2734099849498500   # Experiment Closeout 1013471 Liang
    6525464983064452   # Experiment Closeout 1013473 Liang
    3488723388813188   # Experiment Closeout 1013474 Cryan
    5627679446355844   # Experiment Closeout 1013475 Cryan
    750808439148420    # Experiment Closeout 1013476 Cryan
    4348105542553476   # Experiment Closeout 1013477 Cryan
    8515338363686788   # Experiment Closeout 1013478 Cryan
    7173105572073348   # Experiment Closeout 1013482 Dakovski
    8041378052263812   # Experiment Closeout 1014041 Yano
    8129693250178948   # Experiment Closeout 1016208 Bradforth
    1648187698794372   # Experiment Closeout 1016213 Mitrano
    184444053835652    # Experiment Closeout 1018646 Rudenko
    5778829284953988   # Experiment Closeout L-10227
    6933016647520132   # Experiment Closeout L-10246 Vura-Weis
    1510360561438596   # Experiment Closeout L-10323 Yano
    8046842856034180   # Experiment Closeout L-10343 Calegari
    4392390950342532   # Experiment Closeout L-10358 Ayyer
    1010964870680452   # Experiment Closeout L-10379 Nibbering
    1227780725362564   # Experiment Closeout L-10396 Ullrich
    4192403376263044   # Experiment Closeout L-10436 Khalil
    5926503401344900   # Experiment Closeout L-10450 Green
    1192166856544132   # Experiment Closeout L-10470 Rudenko
    5432768456511364   # Experiment Closeout X-10093 Cryan
    3432370258530180   # Experiment Closeout X-10168 Cryan
    3259075307458436   # Experiment Closeout X-10169 Kunnus
    4782937757142916   # Experiment Closeout X-10175 Dakovski
    2749350199381892   # Experiment Closeout X-10187 Dakovski

    # Special / COMM
    481996698505092    # Experiment Closeout COMM
    2410093417025412   # Experiment Closeout COMM
    8320071495536516   # Experiment Closeout COMM & DAQ & JF
    937880101801860    # Experiment Closeout Detector
    6122514434445188   # Experiment Closeout DREAM COMM
    5965645048926084   # Experiment Closeout DREAM Early Science
    3551220593545092   # Experiment Closeout Early Science Dakovski
    1854943124213636   # Experiment Closeout Nanofocus COMM
    6883503719272324   # Experiment Closeout PCS
    8609161449262980   # Experiment Closeout PCS
    4968937758347140   # Experiment Closeout SVLS COMM
)

TOTAL=${#SHEET_IDS[@]}
COUNT=0
SUCCESS=0
FAILED=0

echo "Total sheets to process: $TOTAL"
echo ""

for SHEET_ID in "${SHEET_IDS[@]}"; do
    COUNT=$((COUNT + 1))
    echo "[$COUNT/$TOTAL] Processing sheet $SHEET_ID..."

    if uv run scripts/pull.py --sheet-id "$SHEET_ID" --db-path "$DB_PATH"; then
        SUCCESS=$((SUCCESS + 1))
    else
        FAILED=$((FAILED + 1))
        echo "  WARNING: Failed to process sheet $SHEET_ID"
    fi

    sleep 0.2  # Rate limit: 300 req/min → 0.2s minimum between requests
done

echo ""
echo "============================================================"
echo "COMPLETE"
echo "============================================================"
echo "  Total:   $TOTAL"
echo "  Success: $SUCCESS"
echo "  Failed:  $FAILED"
echo ""
echo "Database: $DB_PATH"
echo ""
echo "Summary:"
sqlite3 "$DB_PATH" "SELECT instrument, COUNT(*) as sheets FROM sheets GROUP BY instrument ORDER BY sheets DESC"
