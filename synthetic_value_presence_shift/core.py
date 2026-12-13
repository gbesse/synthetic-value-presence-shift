
def run(data):
    field=data["field"]
    if not isinstance(field,str) or not field:
        raise ValueError("field")
    def counts(rows):
        if not isinstance(rows,list) or len(rows)>50000 or any(not isinstance(row,dict) for row in rows):
            raise ValueError("records")
        absent=sum(field not in row for row in rows)
        null=sum(field in row and row[field] is None for row in rows)
        return dict(absent=absent,null=null,present_value=len(rows)-absent-null)
    return dict(reference=counts(data["reference"]),generated=counts(data["generated"]))
