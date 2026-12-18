def polindrom(s):
    if s==s[::-1]:
        return True
    else:
        return False

print(polindrom("non"))
print(polindrom("salom"))
