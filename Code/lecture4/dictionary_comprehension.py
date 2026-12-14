# dictionary comprehension and adding logic init.
my_dict = {'Germany':'Berlin', 'France':'Paris', 'USA':'Washington DC'}
packed_dict = {**my_dict}
print(packed_dict)

locations = my_dict.copy()
# print({capital: country for country, capital in locations.items()})
print({country: capital for country, capital in locations.items() if capital.startswith('B')})