# def add_item(item, items=None):
#     if items is None:
#         items = []
#     items.append(item)
#     return items
#
# print(add_item('a'))
# print(add_item(''))

def string_has_2_Bs(str):
    str = str.lower()
    if str.count('b') == 2:
        return True
    else:
        return False

sentences = [
    'bad sentence, bad grammar',
    'This bbq is nice.',
    'should begin with upper case though, buddy.'
    ]

print(*filter(lambda s: s.endswith('.') and s[0].lower() != s[0],
              filter(string_has_2_Bs, sentences)), sep='\n')

print(*[sent for sent in sentences if (sent[0] == sent[0].upper()
                                       and sent[-1] in ('.')
                                       and string_has_2_Bs(sent))], sep='\n')

print(*[sent for sent in sentences if (sent[0] == sent[0].upper()
                                       and sent.endswith('.')
                                       and string_has_2_Bs(sent))], sep='\n')