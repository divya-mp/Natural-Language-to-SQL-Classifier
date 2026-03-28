import json
def make_dataset(dataset, data, question, sql, sql_queries):
    val = dataset.get(data, [])
    tup =(question, sql)
    val.append(tup)
    dataset[data] = val
    sql_queries.add(sql)
    return dataset, sql_queries

def read_data(filename):
    """Read the data from a json file.

    Keyword arguments:
    filename -- the name of a json file
    """
    with open(filename,'r') as f:
        data ={}
        sql_queries = set()
        json_data = json.load(f)
        for d in json_data:
            data, sql_queries = make_dataset(data, d["data"],d["question"] ,d["sql"], sql_queries)
    keys = data.keys()
    if len(keys)<3:
        if "train" not in keys:
            data["train"] =[]
        if "dev" not in keys:
            data["dev"] =[]
        if "test" not in keys:
            data["test"] =[]
    return data, sql_queries

