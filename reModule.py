import re
#command = 'alexa you know what I would like you to open paint app'
command = 'ssl open microsoft word app'
lst = re.findall('\S.* open ([a-z ]+) app', command)
print(lst)
print(lst[0])