def harf_soni(matn,harf):
    sanoq = 0
    for i in matn:
        if i==harf:
            sanoq += 1

    return sanoq
matn = input("Matn kiriting: ")
harf = input("Qaysi harfni qidiryapsiz? ")

natija = harf_soni(matn,harf)

print(f"'{harf}' harfi {natija} marta qatnashgan.")