import json
import re

x = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}


json.dumps(x, indent=4, separators=(". ", " = "))
print(json.dumps(x))

txt = "The rain in Spain stays mainly in the plain"
y = re.search("^The.*plain$", txt)
print(y)