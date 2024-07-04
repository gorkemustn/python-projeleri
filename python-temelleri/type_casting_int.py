i = 35
tofloat = float(i)

print("int ==> float: ", tofloat, "tip:", type(tofloat) )

tobool = bool(i)
print("int ==> bool:", tobool, "tip:", type(tobool) )

tostr = str(i)
print("int ==> str:", tostr, "tip:", type(tostr) )

#yukadıda int e çevirdik aşağıda floata çevirecem

f = 10.7

toint = int(f)
print("float ==> int", toint, "tip:", type(toint) )

tobool = bool(f)
print("float ==> bool", tobool, "tip:", type(tobool) )

tostr = str(f)
print("float ==> str", tostr, "tip:", type(tostr) )

# yukarıdaki işlemlerden sonra bide boola çeviri yapıcaz

b = 68

toint = int(b)
print("bool ==> int ", toint, "tip=", type(toint) )

s = "deneme"

tobool = bool(s)
print("hello")

print("tostr ==> tobool", tobool, "tip", type(tobool))
print("tostr ==> tofloat", tofloat, "tip", type(tofloat))



