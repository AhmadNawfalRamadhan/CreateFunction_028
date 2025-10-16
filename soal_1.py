#input
try :
 suhu =float(input("Inputkan Besaran suhu: "))
except ValueError as e :
    print("error : ", e)
    exit()
format_suhu = input("Format suhu (C/F/K): ")
konversi_suhu= input("Konversi suhu (C/F/K): ")
hasil = " "

#proses
# x = suhu
# y = formatsuhu
# z = konversisuhu
def konversi_suhu(x, y, z) :
    global hasil
    #cek kondisi celcius -> farenheit
    if format_suhu == 'c' and z== 'f' : 
        f = (9/5) * x + 32
        hasil = f'{f}{z.upper()}'
    # cek kondisi celcius -> kelvin
    elif y == 'c' and z== 'k' :
        k = x + 273.15
        hasil = f'{k}{z.upper()}'
    # cek kondisi farenheit -> celcius
    elif y == 'f' and z== 'c' : 
        c =(x - 32) * (5/9)
        hasil = f'{c}{z.upper()}'
    # cek kondisi farenheit -> kelvin
    elif y == 'f' and z== 'k' :
        k = (5/9) * x + 459.67
        hasil = f'{k}{z.upper()}'
    # cek kondisi kelvin -> celcius
    elif y == 'k' and z== 'c' :
        c = x - 273.15
        hasil = f'{c}{z.upper()}'
    # cek kondisi kelvin -> farenheit
    elif y == 'k' and z== 'f' : 
        f = (9/5) * (x - 273.15) + 32
        hasil = f'{f}{z.upper()}'
    else :
        hasil = "Konversi nilai tidak Valid"
if(format_suhu == konversi_suhu) : 
    hasil = f'{suhu} {format_suhu.upper()}'
else :
    konversi_suhu(suhu, format_suhu, konversi_suhu)  

#output
print(hasil)


    