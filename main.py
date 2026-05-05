class QueryEngine:
    def __init__(self):
        self.db = {}

    def create_table(self, table_name, columns):
        self.db[table_name] = columns

    def insert_into(self, table_name, data):
        if table_name not in self.db:
            raise ValueError("Table not found")
        self.db[table_name].append(data)

    def select_from(self, table_name):
        if table_name not in self.db:
            raise ValueError("Table not found")
        return self.db[table_name]

    def update_in(self, table_name, data, condition):
        if table_name not in self.db:
            raise ValueError("Table not found")
        for i, row in enumerate(self.db[table_name]):
            if condition(row):
                self.db[table_name][i] = data

    def delete_from(self, table_name, condition):
        if table_name not in self.db:
            raise ValueError("Table not found")
        self.db[table_name] = [row for row in self.db[table_name] if not condition(row)]

    def join_tables(self, table1, table2, on):
        if table1 not in self.db or table2 not in self.db:
            raise ValueError("Table not found")
        result = []
        for row1 in self.db[table1]:
            for row2 in self.db[table2]:
                if row1[on] == row2[on]:
                    result.append({**row1, **row2})
        return result

    def group_by(self, table_name, by, agg):
        if table_name not in self.db:
            raise ValueError("Table not found")
        result = {}
        for row in self.db[table_name]:
            key = row[by]
            if key not in result:
                result[key] = []
            result[key].append(row)
        for key, rows in result.items():
            result[key] = agg(rows)
        return result

def main():
    engine = QueryEngine()
    engine.create_table("users", [{"id": 1, "name": "John"}, {"id": 2, "name": "Jane"}])
    engine.create_table("orders", [{"id": 1, "user_id": 1, "total": 100}, {"id": 2, "user_id": 1, "total": 200}])
    print(engine.select_from("users"))
    print(engine.join_tables("users", "orders", "id"))
    print(engine.group_by("orders", "user_id", lambda x: sum(row["total"] for row in x)))

if __name__ == "__main__":
    main()