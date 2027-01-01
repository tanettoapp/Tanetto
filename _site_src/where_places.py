"""The 84 real places of the daily game /where (see where.py). APPEND ONLY: the position in this list is the number saved on
players' devices and used by the calendar, so a new place goes at the bottom and nothing is ever moved or removed.

id | country codes | latitude | longitude | time zone | first detail (x,y from 0 to 1 in the picture) | second detail (used from the second lap)
"""
RAW = """
pyramids|EG|29.979|31.134|Africa/Cairo|.50,.63|.14,.58
santorini|GR|36.461|25.376|Europe/Athens|.13,.52|.58,.55
matterhorn|CH|45.977|7.659|Europe/Zurich|.12,.84|.49,.20
fjords|NO|62.107|7.094|Europe/Oslo|.78,.66|.62,.78
lapland|FI|68.420|27.410|Europe/Helsinki|.35,.82|.78,.84
iceland|IS|64.942|-23.307|Atlantic/Reykjavik|.25,.68|.50,.25
sahara|MA|31.100|-3.980|Africa/Casablanca|.76,.80|.24,.30
petra|JO|30.322|35.452|Asia/Amman|.50,.90|.50,.34
safari|KE|-2.650|37.260|Africa/Nairobi|.78,.50|.36,.60
victoria|ZM,ZW|-17.924|25.857|Africa/Lusaka|.16,.38|.66,.78
tajmahal|IN|27.175|78.042|Asia/Kolkata|.16,.70|.50,.55
angkor|KH|13.413|103.867|Asia/Phnom_Penh|.44,.84|.88,.50
bali|ID|-8.370|115.130|Asia/Makassar|.86,.60|.18,.30
maldives|MV|4.200|73.400|Indian/Maldives|.44,.38|.24,.58
reef|AU|-18.290|147.700|Australia/Brisbane|.34,.42|.82,.60
sydney|AU|-33.857|151.215|Australia/Sydney|.12,.40|.18,.74
banff|CA|51.322|-116.186|America/Edmonton|.34,.88|.52,.48
hawaii|US|19.420|-155.290|Pacific/Honolulu|.86,.62|.22,.62
galapagos|EC|-.283|-90.550|Pacific/Galapagos|.33,.86|.78,.80
machupicchu|PE|-13.163|-72.545|America/Lima|.56,.74|.50,.52
uyuni|BO|-20.130|-67.490|America/La_Paz|.72,.62|.50,.92
patagonia|AR,CL|-50.200|-73.000|America/Punta_Arenas|.67,.88|.50,.36
moai|CL|-27.126|-109.277|Pacific/Easter|.86,.50|.53,.46
antarctica|AQ|-64.500|-57.400|Antarctica/Palmer|.64,.50|.32,.72
amazonia|BR|-3.100|-60.020|America/Manaus|.52,.66|.06,.28
amsterdam|NL|52.373|4.900|Europe/Amsterdam|.82,.66|.38,.66
baikal|RU|53.200|107.400|Asia/Irkutsk|.20,.50|.54,.66
barcelona|ES|41.400|2.160|Europe/Madrid|.30,.90|.36,.28
berlin|DE|52.516|13.378|Europe/Berlin|.90,.55|.50,.15
bialowieza|PL|52.750|23.850|Europe/Warsaw|.17,.84|.44,.58
bodensee|DE|47.544|9.683|Europe/Berlin|.78,.90|.30,.22
busan|KR|35.097|129.011|Asia/Seoul|.90,.58|.40,.55
chamonix|FR|45.924|6.870|Europe/Paris|.46,.70|.22,.52
chichenitza|MX|20.683|-88.569|America/Merida|.50,.74|.44,.30
cinqueterre|IT|44.107|9.727|Europe/Rome|.72,.88|.50,.52
cocora|CO|4.638|-75.487|America/Bogota|.24,.86|.33,.14
dolomiti|IT|46.619|12.303|Europe/Rome|.24,.78|.50,.40
efes|TR|37.939|27.341|Europe/Istanbul|.26,.80|.50,.38
fuji|JP|35.500|138.800|Asia/Tokyo|.40,.72|.29,.34
gdansk|PL|54.350|18.657|Europe/Warsaw|.70,.76|.31,.26
granada|ES|37.176|-3.588|Europe/Madrid|.90,.88|.42,.30
grandcanyon|US|36.060|-112.110|America/Phoenix|.90,.66|.58,.26
greatwall|CN|40.438|116.562|Asia/Shanghai|.84,.54|.46,.36
guilin|CN|24.930|110.450|Asia/Shanghai|.44,.76|.90,.48
highlands|GB|57.300|-5.000|Europe/London|.78,.68|.32,.58
hokkaido|JP|43.200|144.300|Asia/Tokyo|.80,.56|.44,.52
iguacu|AR,BR|-25.695|-54.437|America/Sao_Paulo|.34,.22|.82,.50
istanbul|TR|41.008|28.978|Europe/Istanbul|.46,.76|.48,.48
jeju|KR|33.458|126.942|Asia/Seoul|.50,.84|.60,.40
jiufen|TW|25.110|121.845|Asia/Taipei|.78,.48|.48,.34
kamchatka|RU|54.430|160.140|Asia/Kamchatka|.14,.90|.58,.78
kapadokya|TR|38.643|34.829|Europe/Istanbul|.18,.44|.64,.72
keukenhof|NL|52.270|4.546|Europe/Amsterdam|.16,.56|.38,.76
kinderdijk|NL|51.883|4.640|Europe/Amsterdam|.50,.80|.80,.50
krakow|PL|50.054|19.935|Europe/Warsaw|.76,.78|.32,.66
kyoto|JP|34.967|135.773|Asia/Tokyo|.20,.74|.50,.56
lencois|BR|-2.530|-43.120|America/Fortaleza|.30,.50|.54,.80
london|GB|51.501|-.125|Europe/London|.22,.36|.86,.80
montsaintmichel|FR|48.636|-1.511|Europe/Paris|.28,.88|.50,.52
moskva|RU|55.753|37.621|Europe/Moscow|.90,.70|.50,.52
neuschwanstein|DE|47.558|10.750|Europe/Berlin|.06,.60|.55,.50
newyork|US|40.775|-73.970|America/New_York|.55,.90|.50,.66
pamukkale|TR|37.924|29.123|Europe/Istanbul|.30,.18|.60,.88
paris|FR|48.858|2.295|Europe/Paris|.90,.62|.50,.72
piter|RU|59.941|30.308|Europe/Moscow|.84,.62|.44,.50
provence|FR|43.840|5.980|Europe/Paris|.52,.48|.50,.80
purmamarca|AR|-23.745|-65.500|America/Argentina/Jujuy|.10,.66|.48,.72
rio|BR|-22.950|-43.165|America/Sao_Paulo|.28,.86|.38,.38
roma|IT|41.890|12.492|Europe/Rome|.84,.74|.50,.50
schwarzwald|DE|48.200|8.200|Europe/Berlin|.84,.74|.40,.54
seorak|KR|38.120|128.465|Asia/Seoul|.52,.90|.50,.50
seoul|KR|37.580|126.977|Asia/Seoul|.18,.28|.56,.58
sevilla|ES|37.386|-5.992|Europe/Madrid|.40,.86|.52,.30
shanghai|CN|31.240|121.500|Asia/Shanghai|.78,.82|.38,.34
sunmoonlake|TW|23.860|120.915|Asia/Taipei|.78,.80|.80,.30
taipei101|TW|25.034|121.565|Asia/Taipei|.72,.84|.50,.50
taroko|TW|24.158|121.622|Asia/Taipei|.34,.80|.48,.56
tatry|PL|49.198|20.070|Europe/Warsaw|.10,.76|.40,.46
tenerife|ES|28.272|-16.642|Atlantic/Canary|.16,.68|.50,.30
titicaca|PE|-15.820|-69.970|America/Lima|.66,.40|.72,.72
tokyo|JP|35.710|139.811|Asia/Tokyo|.34,.84|.20,.40
venezia|IT|45.438|12.336|Europe/Rome|.10,.50|.44,.40
wadden|NL|53.449|5.626|Europe/Amsterdam|.55,.62|.40,.46
zhangjiajie|CN|29.345|110.480|Asia/Shanghai|.34,.36|.68,.60
"""
PLACES = []
for line in RAW.strip().splitlines():
    i, cc, lat, lon, tz, a, b = line.split("|")
    PLACES.append({"id": i, "cc": cc.split(","), "lat": float(lat), "lon": float(lon), "tz": tz,
                   "a": tuple(map(float, a.split(","))), "b": tuple(map(float, b.split(",")))})
IDS = [p["id"] for p in PLACES]
assert len(set(IDS)) == len(IDS) == 84
