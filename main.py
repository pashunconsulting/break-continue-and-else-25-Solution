lines = """2012,Rowing,Hungary,gold,1
2012,Gymnastics,United States,gold,2
2008,Gymnastics,Australia,silver,4
2012,Swimming,Belgium,silver,4
2016,Football / Soccer,Sweden,silver,2
2016,Synchronized Swimming,Finland,gold,2
2004,Gymnastics,Australia,gold,2
2016,Football / Soccer,Italy,bronze,0
2012,Modern Pentathlon,Cuba,bronze,6
2004,Swimming,Soviet Union,silver,5
2016,Modern Pentathlon,Canada,bronze,4
2008,Football / Soccer,Finland,silver,4
2016,Swimming,Austria,silver,1
2012,Cycling,Austria,silver,5
2016,Swimming,East Germany,silver,3
2008,Athletics,Austria,bronze,6
2004,Rowing,Bulgaria,s,0
2008,Volleyball,Turkey,bronze,2
2004,Athletics,Norway,silver,2
2008,Football / Soccer,Great Britain,bronze,2
2008,Rowing,Cuba,bronze,2
2012,Cycling,Austria,bronze,5
8,Athletics,South Korea,gold,1
2016,Cycling,Canada,silver,6
2004,Rowing,West Germany,gold,6
2016,Football / Soccer,Italy,silver,3
2004,Rowing,Bulgaria,gold,5
2004,Football / Soccer,Germany,bronze,4
2008,Gymnastics,Italy,g,1
2004,Cycling,Australia,silver,6
2004,Gymnastics,Commonwealth of Independent States,bronze,4
2004,Swimming,Belgium,silver,6
2008,Cycling,United States,gold,2
2004,Football / Soccer,Bulgaria,silver,1
2008,Tennis,Denemark,gold,2
2016,Athletics,Finland,gold,0
2008,Rowing,Bulgaria,s,2
4,Football / Soccer,Bulgaria,gold,2
2016,Athletics,Netherlands,silver,6
2004,Swimming,Finland,bronze,4
2004,Athletics,Czechoslovakia,bronze,1
2004,Cycling,Netherlands,gold,1
2012,Swimming,West Germany,gold,5
16,Synchronized Swimming,Netherlands,gold,4
2016,Cycling,Sweden,s,5
2008,Gymnastics,Bulgaria,bronze,4
2016,Gymnastics,Hungary,gold,0
2004,Swimming,Belgium,gold,6
2016,Cycling,Australia,gold,2
2004,Volleyball,Commonwealth of Independent States,silver,4
2008,Volleyball,Netherlands,bronze,0
2016,Athletics,Norway,bronze,4
2008,Cycling,Turkey,bronze,0
2008,Synchronized Swimming,Australia,bronze,4
2004,Cycling,Hungary,silver,0
2004,Synchronized Swimming,Commonwealth of Independent States,bronze,2
2008,Swimming,West Germany,gold,1
2012,Football / Soccer,East Germany,silver,1
2004,Tennis,Commonwealth of Independent States,bronze,2
2016,Synchronized Swimming,Romania,silver,0
2012,Football / Soccer,Norway,bronze,6
2016,Swimming,Turkey,gold,3
2012,Athletics,Japan,silver,0
2012,Gymnastics,Netherlands,bronze,5
2004,Swimming,West Germany,bronze,5
2008,Swimming,Russia,gold,1
2004,Football / Soccer,Soviet Union,gold,5
2004,Swimming,Australia,bronze,1
2008,Modern Pentathlon,East Germany,bronze,4
2004,Cycling,China,silver,5
2016,Gymnastics,Austria,silver,3
2008,Swimming,East Germany,bronze,6
2008,Gymnastics,Canada,bronze,0
2012,Synchronized Swimming,Czechoslovakia,silver,5
2016,Athletics,South Korea,bronze,2
2008,Cycling,Finland,gold,0
2016,Synchronized Swimming,Great Britain,gold,5
2012,Football / Soccer,Hungary,bronze,2
12,Swimming,Switzerland,bronze,1
2012,Synchronized Swimming,Japan,gold,0
2008,Rowing,Netherlands,gold,2
2012,Cycling,France,silver,6
2004,Athletics,Bulgaria,gold,4
2012,Athletics,Finland,gold,5
2004,Gymnastics,Germany,bronze,2
2016,Swimming,Canada,silver,4
2012,Cycling,West Germany,gold,5
2012,Volleyball,Bulgaria,silver,5
2008,Rowing,Norway,gold,1
2004,Gymnastics,United States,bronze,0
2008,Volleyball,Sweden,silver,5
2004,Volleyball,Hungary,silver,3
2008,Football / Soccer,Switzerland,silver,0
2016,Synchronized Swimming,East Germany,bronze,1
2008,Modern Pentathlon,Switzerland,silver,2
2008,Cycling,Australia,bronze,2
2016,Synchronized Swimming,Soviet Union,bronze,3
2016,Synchronized Swimming,Russia,bronze,4
2008,Athletics,Soviet Union,silver,5
2016,Tennis,China,gold,0
2012,Cycling,United States,bronze,2
2012,Tennis,Austria,silver,6
2008,Synchronized Swimming,Russia,gold,5
2004,Football / Soccer,Denemark,gold,4
2012,Tennis,Norway,bronze,4
2008,Cycling,South Korea,gold,4
2004,Synchronized Swimming,Finland,gold,0
2004,Cycling,Sweden,bronze,2
2004,Modern Pentathlon,Bulgaria,silver,5
2008,Gymnastics,Japan,bronze,1
2004,Volleyball,Soviet Union,silver,0
2008,Rowing,Norway,silver,6
2004,Tennis,Austria,silver,5
2004,Synchronized Swimming,Japan,silver,1
2012,Modern Pentathlon,Commonwealth of Independent States,silver,2
2008,Swimming,Commonwealth of Independent States,silver,4
2008,Football / Soccer,Switzerland,bronze,5
2016,Football / Soccer,Czechoslovakia,gold,0
2008,Cycling,Commonwealth of Independent States,bronze,3
2004,Tennis,Soviet Union,silver,4
2012,Tennis,Sweden,silver,5
2012,Cycling,Finland,bronze,2
2012,Rowing,Sweden,bronze,1
2012,Modern Pentathlon,Switzerland,gold,6
2016,Tennis,Austria,gold,3
2016,Volleyball,Czechoslovakia,bronze,4
2008,Athletics,Australia,gold,2
2004,Athletics,Denemark,gold,1
2004,Football / Soccer,Norway,silver,1
2008,Swimming,Hungary,gold,2
2016,Gymnastics,Czechoslovakia,gold,3
2008,Cycling,Sweden,silver,1
2008,Swimming,Canada,bronze,5
2016,Gymnastics,Great Britain,silver,5
2016,Tennis,Great Britain,bronze,5
2004,Tennis,Cuba,silver,5
2004,Rowing,Hungary,gold,6
2008,Synchronized Swimming,Netherlands,bronze,5
2004,Volleyball,Australia,gold,1
2008,Modern Pentathlon,Denemark,silver,1
2004,Synchronized Swimming,Czechoslovakia,gold,1
2012,Football / Soccer,Switzerland,gold,2
2012,Athletics,Turkey,bronze,0
2008,Volleyball,Switzerland,bronze,6
2012,Cycling,Switzerland,bronze,6
2016,Synchronized Swimming,Russia,gold,1
2016,Volleyball,Finland,bronze,3
2004,Gymnastics,Netherlands,gold,2
2008,Cycling,Italy,silver,0
2016,Football / Soccer,Austria,gold,0
2016,Gymnastics,Norway,bronze,0
2016,Rowing,East Germany,bronze,5
2012,Rowing,Canada,silver,5
2016,Swimming,Soviet Union,silver,4
2008,Athletics,Denemark,gold,6"""
lines = lines.split('\n')
years, disciplines, countries, medal_types, number_of_medals = [], [], [], [], []

for line in lines:
    parts = line.split(',')

    year = int(parts[0])
    discipline = parts[1].strip()
    country = parts[2].strip()
    medal_type = parts[3].strip()
    medals = int(parts[4])

    years.append(year)
    disciplines.append(discipline)
    countries.append(country)
    medal_types.append(medal_type)
    number_of_medals.append(medals)

results = []
for line in lines:
  parts = line.split (',')
  single_result = {
    'year': int (parts [0]),
    'discipline': parts [1].strip (),
    'country': parts [2].strip (),
    'medal_type': parts [3]. strip (),
    'number_of_medals': int (parts [4])
  }
  results.append (single_result)

for result in results:
  year = result ['year']

  if 2000 <= year <= 2016:
      continue

  print (result)
