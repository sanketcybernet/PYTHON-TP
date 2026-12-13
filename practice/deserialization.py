import json
json_var = """
{
    "country":{
       "name":"INDIA",
       "language_spoken":[
           {
             "names":["Marathi","Hindi","English"]
            }
        ]
    }
}
"""
var = json.loads(json_var)
print(var)