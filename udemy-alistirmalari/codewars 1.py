def find_needle(haystack):
    index = haystack.index("needle")
    return "found the needle at position{}".format(index)
haystack = ["hay", "junk", "hay", "hay", "moreJunk", "needle", "randomJunk"]
haystack1 = ["hay", "hay", "hay", "moreJunk", "needle", "randomJunk", "erljb"]
haystack2 =["hay","needle", "junk", "hay", "hay",  "randomJunk"]


print(find_needle(haystack))
print(find_needle(haystack1))
print(find_needle(haystack2))


