
def build_dict(hash_table, lst):
    keys = list(hash_table.keys())
    for i in range(len(lst)):
        val = lst[i]
        if isinstance(val, str):
            val = val.strip()
            if val.replace('.', '', 1).isdigit():
                val = float(val)
        hash_table[keys[i]].append(val)
    return hash_table


def merge_hash_table(table_1, table_2):
    for key in table_1:
        table_1[key]=  table_1[key] + table_2[key]
    return table_1

def map_index(lst, sorted_lst):
    mapped = {}
    for elt in sorted_lst:
        index = lst.index(elt)
        mapped[index] =elt
    return mapped

def dict_to_lst(table):
    result = []
    for head in table:
        result += table[head]
    return result

def filter_duplicates(lst):
    result = []
    for elt in lst:
        result.append(elt) if elt not in result else result
    return result




                
        
