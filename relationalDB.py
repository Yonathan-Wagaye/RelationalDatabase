
from os import getcwd
from utility import build_dict, merge_hash_table, map_index, dict_to_lst, filter_duplicates
# 2 classes and The tabel class
# Discription of the two classes
# Classes:
#   File-Name : Products
#   Attributes: ProductCode(*), Description, ListPrice, QantityOnPremises, ReorderLevel, ReorderQnty
#   File-Name : Customers
#   Attributes: CustomerNumber(*), CustomerName, Street, Number,  Town, PostalCode, CreditLimit, CurrentBalance
# OrderNumber(*), ProductCode, OrderQuantity, OrderPrice

class Table(dict):

    def __init__(self, header): # developing table
        for head in header:
            head = head.strip()
            self[head] = []
    
    def compute_max_length(self): 
        max_length = 0
        for head in self:
            for record in self[head]:
                if len(str(record)) > max_length:
                    max_length = len(str(record))
        for head in self:
            if len(head) > max_length:
                max_length = len(str(head))
        return max_length

    def display(self):
        max_length = self.compute_max_length()
        cell_length = max_length+ 2
        header = list(self.keys())
        border = (len(header) * cell_length) * '-'
        print(border)
        print('|',end="")
        for head in header: # display the header
            space = max_length - len(str(head))
            print(f' {head}' + ' '*space +'|' , end="")
        print('\n' + border)
        for  index in range(len(self[header[0]])): # display the content
            print('|',end="")
            for head in header:
                record = self[head][index]
                space = max_length - len(str(record))
                print(f' {record}' + ' '*space +'|' , end="")
            print('\n' + border )


class DataBaseFile:

    def __init__(self, file_name):
        self.file_name = file_name
        self.max_length = 0

        def file_dict():
            fileIn = open(self.file_name, 'r')
            header = fileIn.readline()
            header = header.strip().split(',') 
            table_dict = Table(header)
            for line in fileIn:
                line = line.strip().split(',')
                table_dict = build_dict(table_dict, line)
            return table_dict
        self.tabular_form = file_dict()
        self.header = list(self.tabular_form.keys())
  

    def write_data(self):
        fileIn = open(self.file_name, 'w')
        table = self.tabular_form
        header = self.header
        n = len(table[header[0]])
        header = ','.join(header)
        fileIn.write(header+'\n')
        for i in range(n):
            row = self.get_row(i)
            row = dict_to_lst(row)
            row = [str(elt) for elt in row]
            row = ','.join(row)
            fileIn.write(row+'\n')
        fileIn.close()
    
            

    def add_row(self, row):
        table = self.tabular_form
        self.tabular_form = build_dict(table, row)
        self.write_data()

    def remove_row(self, index):
        table = self.tabular_form
        if index  <= len(table[self.header[0]]) - 2:
            for head in table:
                table[head] = table[head][:index] + table[head][index+1:]
        else:
            for head in table:
                table[head] = table[head][:-1]
    
        self.write_data()
    
    

    def display_tabular_data(self):
        self.tabular_form.display()

    def get_row(self, index):
        table = self.tabular_form
        result_hash_table = Table(self.header)
        for key in table:
            result_hash_table[key] = [table[key][index]]
        return result_hash_table
    
    
    def selection(self, predicate, col_name): # selcetion operation
        col = self.tabular_form[col_name]
        result = Table(self.header)
        for record in col:
            if record == predicate:
                index = col.index(record)
                row = self.get_row(index)
                result = merge_hash_table(result, row)
        return result

    def projection(self, domains, duplicates=True): # the projection operation  
        table = self.tabular_form
        header =  self.header
        projected_header= []
        for head in header:
            if head in domains:
                projected_header.append(head)
        result = Table(projected_header)
        for proj_head in projected_header:
            if duplicates:
                result[proj_head] = table[proj_head]
            else:
                col= table[proj_head]
                no_dup=[]
                for dup in col:
                    if dup not in no_dup:
                        no_dup.append(dup)
                result[proj_head]=no_dup
                    
        return result
   

    def group_by(self, col_name):
        table = self.tabular_form
        order_col = table[col_name]
        copy_order_col = order_col + []
        order_col = sorted(order_col)
        print(order_col)
        index_map = map_index(copy_order_col, order_col)
        result = Table(self.header)
        for sorted_index in index_map:
            row = self.get_row(sorted_index)
            result =  merge_hash_table(result, row)
        return result
    
    def join(self, otherFile):
        table1 = self.tabular_form
        table2 = otherFile.tabular_form
        header1 = self.header
        header2 = otherFile.header
        merged = header1 + header2
        union = []
        common_head = header1[0]
        for h in merged:
            if h not in union:
                union.append(h)
            else:
                common_head = h
        
        table1_col = table1[common_head]
        table2_col = table2[common_head]
        location_value = {}
        for content in table1_col:
            if content in table2_col:
                location_value[(table1_col.index(content), table2_col.index(content))] = content
        result = Table(union)
        for loc_val in location_value:
            row_1 = dict_to_lst(self.get_row(loc_val[0]))
            row_2_table = otherFile.get_row(loc_val[1])
            row_2 = [val for head, val in zip(header2, dict_to_lst(row_2_table)) if head != common_head]
            result = build_dict(result, row_1 + row_2)
        return result
        
FILE_PATH = getcwd()

"""
- Quries
1*. List on the screen the content of any of the 4 files.
2*. Insert, delete or modify 1 row at a time in any of the 4 file.
3*. List all pertinent information for as customer whose specific CustomerNumber is k; the number k is user provided.
4. List the names of all customers (with/without duplicates).
5*. List the description and list price of all products.
6. List the names of all customers who live in a specific Town t (for example t =“Brooklyn”).

7. List the product code, description, order price and order quantity of all orders placed during a specific month m. The latter is user-provide and can be 
   for example “08/2021”.
8. List the names of all customers who ordered a specific product described as k (such as k =“Peaches”) during a specific month m (where m can be “11/2021”).
9*. What is the value of the best order for a product with a specific name k. The value of k is user-supplied and can be “Mince” 
    for example.
10. On what date did we get our most valuable order ever?
11*. What are the last-k orders placed? The value of k is user-provided and can be set to an int value such as 5 or 10 etc.
12. For each product ordered in a specific month m, list the product code and the total number of customers who ordered the product in question.
13. List the names of customers who have not ordered anything in a specific year y; for example, y =“2021”.
14. Name any customer who has ordered more than k-times in a day with k being user-set to an int such as 3, 5, 10, etc.
"""
class UserRequest: 
    def __init__(self, files):
        self.db_files = files # db_files will be a dictionary containing the file name as key and a databasefile obj as value
                              #  db_files = product, customer, order, order_number]
    def display_content(self, file_name): # Query 1
        try:
            file_obj= self.db_files[file_name] 
            file_obj.display_tabular_data()
        except KeyError:
            print("Error: File Doesn't exist")

class SelectionRequest(UserRequest):

    def filter_by_customer_number(self, customerNumber): # Query 3
        dbFile = self.db_files['customer']
        customerNumber = self._coerce(customerNumber, 'CustomerNumber', dbFile)
        return dbFile.selection(customerNumber, 'CustomerNumber')

    def filter_by_town(self, town): # Query 6
        dbFile = self.db_files['customer']
        return dbFile.selection(town, 'Town')

    def _coerce(self, value, col_name, db_file):
        sample = db_file.tabular_form[col_name][0] if db_file.tabular_form[col_name] else value
        if isinstance(sample, float):
            try:
                return float(value)
            except ValueError:
                return value
        return value


class ProjectionRequest(UserRequest):

    def list_description_price(self): # Query 5
        dbFile = self.db_files['products']
        return dbFile.projection(['Description', 'ListPrice'])

    def list_customer_names(self, duplicates=True): # Query 4
        dbFile = self.db_files['customer']
        return dbFile.projection(['CustomerName'], duplicates=duplicates)


class QueryRequest(UserRequest):

    def orders_in_month(self, month): # Query 7
        products = self.db_files['products']
        details = self.db_files['order_details']
        joined = products.join(details)
        order_nums = set(self._order_numbers_in_month(month))
        cols = list(joined.keys())
        result = Table(cols)
        n = len(joined[cols[0]])
        for i in range(n):
            if joined['OrderNumber'][i] in order_nums:
                row = Table(cols)
                for col in joined:
                    row[col] = [joined[col][i]]
                result = merge_hash_table(result, row)
        return result

    def customers_who_ordered_product_in_month(self, product_name, month): # Query 8
        products = self.db_files['products']
        details = self.db_files['order_details']
        customers = self.db_files['customer']
        orders = self.db_files['orders']
        order_nums = set(self._order_numbers_in_month(month))
        product_codes = set()
        for i, desc in enumerate(products.tabular_form['Description']):
            if desc == product_name:
                product_codes.add(products.tabular_form['ProductCode'][i])
        customer_nums = set()
        for i, onum in enumerate(details.tabular_form['OrderNumber']):
            if onum in order_nums and details.tabular_form['ProductCode'][i] in product_codes:
                for j, o in enumerate(orders.tabular_form['OrderNumber']):
                    if o == onum:
                        customer_nums.add(orders.tabular_form['CustomerNumber'][j])
        result = Table(customers.header)
        for num in customer_nums:
            row = customers.selection(num, 'CustomerNumber')
            result = merge_hash_table(result, row)
        return result

    def best_order_value_for_product(self, product_name): # Query 9
        products = self.db_files['products']
        details = self.db_files['order_details']
        joined = products.join(details)
        best = None
        n = len(joined[list(joined.keys())[0]])
        for i in range(n):
            if joined['Description'][i] == product_name:
                value = joined['OrderQuantity'][i] * joined['OrderPrice'][i]
                if best is None or value > best:
                    best = value
        return best

    def most_valuable_order_date(self): # Query 10
        details = self.db_files['order_details']
        orders = self.db_files['orders']
        totals = {}
        for i, onum in enumerate(details.tabular_form['OrderNumber']):
            value = details.tabular_form['OrderQuantity'][i] * details.tabular_form['OrderPrice'][i]
            totals[onum] = totals.get(onum, 0) + value
        best_order = max(totals, key=totals.get)
        for i, onum in enumerate(orders.tabular_form['OrderNumber']):
            if onum == best_order:
                return orders.tabular_form['OrderDate'][i], totals[best_order]
        return None, totals[best_order]

    def last_k_orders(self, k): # Query 11
        orders = self.db_files['orders']
        table = orders.tabular_form
        dates = table['OrderDate']
        indexed = sorted(range(len(dates)), key=lambda i: self._parse_date(dates[i]))
        last_indices = indexed[-k:]
        result = Table(orders.header)
        for i in last_indices:
            result = merge_hash_table(result, orders.get_row(i))
        return result

    def product_customer_counts_in_month(self, month): # Query 12
        products = self.db_files['products']
        details = self.db_files['order_details']
        orders = self.db_files['orders']
        order_nums = set(self._order_numbers_in_month(month))
        counts = {}
        for i, onum in enumerate(details.tabular_form['OrderNumber']):
            if onum not in order_nums:
                continue
            code = details.tabular_form['ProductCode'][i]
            cust = None
            for j, o in enumerate(orders.tabular_form['OrderNumber']):
                if o == onum:
                    cust = orders.tabular_form['CustomerNumber'][j]
                    break
            if cust is None:
                continue
            if code not in counts:
                counts[code] = set()
            counts[code].add(cust)
        result = Table(['ProductCode', 'CustomerCount'])
        for code, custs in counts.items():
            result = build_dict(result, [code, len(custs)])
        return result

    def customers_without_orders_in_year(self, year): # Query 13
        customers = self.db_files['customer']
        orders = self.db_files['orders']
        ordered = set()
        for i, date in enumerate(orders.tabular_form['OrderDate']):
            if str(year) in date.split('/')[-1]:
                ordered.add(orders.tabular_form['CustomerNumber'][i])
        result = Table(['CustomerName'])
        for i, num in enumerate(customers.tabular_form['CustomerNumber']):
            if num not in ordered:
                result = build_dict(result, [customers.tabular_form['CustomerName'][i]])
        return result

    def customers_with_more_than_k_orders_per_day(self, k): # Query 14
        orders = self.db_files['orders']
        customers = self.db_files['customer']
        day_counts = {}
        for i in range(len(orders.tabular_form['OrderNumber'])):
            key = (orders.tabular_form['CustomerNumber'][i], orders.tabular_form['OrderDate'][i])
            day_counts[key] = day_counts.get(key, 0) + 1
        flagged = {cust for (cust, _), count in day_counts.items() if count > k}
        result = Table(customers.header)
        for num in flagged:
            result = merge_hash_table(result, customers.selection(num, 'CustomerNumber'))
        return result

    def _order_numbers_in_month(self, month):
        orders = self.db_files['orders']
        matched = []
        for i, date in enumerate(orders.tabular_form['OrderDate']):
            parts = date.split('/')
            if len(parts) == 3 and f"{parts[0]}/{parts[2]}" == month:
                matched.append(orders.tabular_form['OrderNumber'][i])
        return matched

    def _parse_date(self, date_str):
        parts = date_str.split('/')
        return (int(parts[2]), int(parts[0]), int(parts[1]))


def load_database():
    data_dir = FILE_PATH + '/sample files/large files/'
    return {
        'products': DataBaseFile(data_dir + 'products2.csv'),
        'customer': DataBaseFile(data_dir + 'customers2.csv'),
        'orders': DataBaseFile(data_dir + 'orders2.csv'),
        'order_details': DataBaseFile(data_dir + 'order_details2.csv'),
    }


def pick_file(db_files):
    print("\nAvailable files:")
    for key in db_files:
        print(f"  - {key}")
    name = input("Enter file name: ").strip()
    if name not in db_files:
        print("Error: file not found.")
        return None
    return db_files[name]


def insert_row(db_files):
    db_file = pick_file(db_files)
    if db_file is None:
        return
    print(f"Columns: {', '.join(db_file.header)}")
    row = []
    for col in db_file.header:
        row.append(input(f"  {col}: ").strip())
    db_file.add_row(row)
    print("Row inserted.")


def delete_row(db_files):
    db_file = pick_file(db_files)
    if db_file is None:
        return
    db_file.display_tabular_data()
    try:
        index = int(input("Enter row index to delete (0-based): ").strip())
        db_file.remove_row(index)
        print("Row deleted.")
    except ValueError:
        print("Error: enter a valid number.")


def main():
    db_files = load_database()
    user = UserRequest(db_files)
    selection = SelectionRequest(db_files)
    projection = ProjectionRequest(db_files)
    queries = QueryRequest(db_files)

    menu = """
========== Relational Database System ==========
 1.  List contents of a file
 2.  Insert a row into a file
 3.  Delete a row from a file
 4.  Customer names (with/without duplicates)
 5.  Product descriptions and list prices
 6.  Customer info by CustomerNumber
 7.  Customers who live in a specific town
 8.  Orders in a specific month (MM/YYYY)
 9.  Customers who ordered a product in a month
10.  Best order value for a product name
11.  Date of the most valuable order ever
12.  Last k orders placed
13.  Product codes and customer counts for a month
14.  Customers with no orders in a year
15.  Customers with more than k orders in one day
 0.  Exit
================================================
"""
    actions = {
        '1': lambda: user.display_content(input("File name (products/customer/orders/order_details): ").strip()),
        '2': lambda: insert_row(db_files),
        '3': lambda: delete_row(db_files),
        '4': lambda: projection.list_customer_names(
            duplicates=input("Show duplicates? (y/n): ").strip().lower() != 'n'
        ).display(),
        '5': lambda: projection.list_description_price().display(),
        '6': lambda: selection.filter_by_customer_number(
            input("CustomerNumber: ").strip()
        ).display(),
        '7': lambda: selection.filter_by_town(input("Town: ").strip()).display(),
        '8': lambda: queries.orders_in_month(input("Month (MM/YYYY): ").strip()).display(),
        '9': lambda: queries.customers_who_ordered_product_in_month(
            input("Product name: ").strip(),
            input("Month (MM/YYYY): ").strip()
        ).display(),
        '10': lambda: print("Best order value:",
            queries.best_order_value_for_product(input("Product name: ").strip())),
        '11': lambda: (lambda d, v: print("Date:", d, "| Total value:", v))(*queries.most_valuable_order_date()),
        '12': lambda: queries.last_k_orders(int(input("k: ").strip())).display(),
        '13': lambda: queries.product_customer_counts_in_month(
            input("Month (MM/YYYY): ").strip()
        ).display(),
        '14': lambda: queries.customers_without_orders_in_year(
            input("Year (e.g. 2021): ").strip()
        ).display(),
        '15': lambda: queries.customers_with_more_than_k_orders_per_day(
            int(input("k: ").strip())
        ).display(),
    }

    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        if choice == '0':
            print("Goodbye.")
            break
        if choice in actions:
            try:
                actions[choice]()
            except Exception as exc:
                print(f"Error: {exc}")
        else:
            print("Invalid option. Try again.")


if __name__ == '__main__':
    main()
