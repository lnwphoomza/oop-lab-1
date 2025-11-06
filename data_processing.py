import csv, os

__location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))

cities = []
with open(os.path.join(__location__, 'Cities.csv')) as f:
    rows = csv.DictReader(f)
    for r in rows:
        cities.append(dict(r))

# # Print first 5 cities only
# for city in cities[:5]:
#     print(city)

# # Print the average temperature of all the cities
# print("The average temperature of all the cities:")
# temps = []
# for city in cities:
#     temps.append(float(city['temperature']))
# print(sum(temps)/len(temps))
# print()

# # Print the average temperature of all the cities
# print("The average temperature of all the cities:")
# temps = [float(city['temperature']) for city in cities]
# print(sum(temps)/len(temps))
# print()

# # Print all cities in Germany
# german = []
# for city in cities:
#     if city['country'] == 'Germany':
#         print(city)

# '''
# Your code here

# '''

# # Print all cities in Spain with a temperature above 12°C

# for city in cities:
#     if city['country'] == 'Spain' and float(city['temperature']) > 12:
#         print(city)

# # Count the number of unique countries
# count = 0
# city1 = 'Germany'
# u = []
# for city in cities:
#         if city['country'] not in u:
#             u.append(city['country'])

# count = len(u)

# print(count)
# # Print the average temperature for all the cities in Germany
# x = 0
# y = 0
# t = []
# for city in cities:
#     if city['country'] == 'Germany' and city['temperature']:
#         t.append(city)
#         x += float(city['temperature'])

# avg = (x / len(t))
# print(avg)
# # Print the max temperature for all the cities in Italy
# o = []
# for city in cities:
#     if city['country'] == 'Italy' and city['temperature']:
#         o.append(float(city['temperature']))

# print(max(o))


# Let's write a function to filter out only items that meet the condition
# Hint: condition will be associated with an anonymous function, e.x., lamdbda x: max(x)
def filter(condition, dict_list):
    temps = []
    for item in dict_list:
        if condition(item):
            temps.append(item)
        return temps
    

filtered_list = filter(lambda x: x['country'] == 'Germany', cities)
print(filtered_list)

def aggregate(aggregation_key, aggregation_function, dict_list):
    values = []
    for item in dict_list:
        try:
            value = aggregation_key(item) if callable(aggregation_key) else item.get(aggregation_key)
            if value is None or value == '':
                continue

            if isinstance(value, str):
                try:
                    value = float(value)
                except ValueError:
                    pass

            values.append(value)

        except Exception:
            continue

    if not values:
        return None

    return aggregation_function(values)

# Print the average temperature of all the cities
my_value = aggregate('temperature', lambda x: sum(x)/len(x), cities)
print(my_value)
print()

# Print all cities in Germany
my_cities = filter(lambda x: x['country'] == 'Germany', cities)
cities_list = [[city['city'], city['country']] for city in my_cities]
print("All the cities in Germany:")
for city in cities_list:
    print(city)
print()

# Print all cities in Spain with a temperature above 12°C
my_cities = filter(lambda x: x['country'] == 'Spain' and float(x['temperature']) > 12.0, cities)
cities_list = [[city['city'], city  ['country'], city['temperature']] for city in my_cities]
print("All the cities in Spain with temperature above 12°C:")
for city in cities_list:
    print(city)
print()

# Count the number of unique countries
my_value = aggregate('country', lambda x: len(set(x)), cities)
print("The number of unique countries is:")
print(my_value)
print()

# Print the average temperature for all the cities in Germany
my_value = aggregate('temperature', lambda x: sum(x)/len(x), filter(lambda x: x['country'] == 'Germany', cities))
print("The average temperature of all the cities in Germany:")
print(my_value)
print()

# Print the max temperature for all the cities in Italy
my_value = aggregate('temperature', lambda x: max(x), filter(lambda x: x['country'] == 'Italy', cities))
print("The max temperature of all the cities in Italy:")
print(my_value)
print()