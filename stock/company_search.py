import csv,pprint

def company_search_request(q):
    with open('static\csv\株式データ.csv',encoding='utf-8') as f:
        reader=csv.reader(f)
        for i in reader:
            if i[1]==q:
                stock_code=i[0]
                stock_name=i[1]
                print(stock_code,stock_name)
                return stock_code,stock_name

q='トヨタ自動車'
company_search_request(q)