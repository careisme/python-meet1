print("Hello World")  #String
print("Halo semua nama saya Siapa")  #String
print("Saya berusia 17 tahun")  #Integer
print("Saya tinggal di bumi")  #String
print("Saya berasal dari kota besar")  #String

#Variabel String
nama = "Catur E."       #String
usia = 17               #Integer
status_menikah = True   #Boolean
tinggi = 170,5          #Float
berat = 65,0            #Float

print(f"Nama saya adalah {nama}, umur saya yaitu {usia}, dan status saya {status_menikah}")
print(f"Badan saya tingginya {tinggi} cm dan berat {berat} kg")

print("------------Pembatas, berikut adalah Operator Aritmatika-----------")

bilangan1 = 10.0
bilangan2 = 8

print(f"Hasil Penjumlahan adalah : {bilangan1 + bilangan2}")
print(f"Hasil Pengurangan adalah : {bilangan1 - bilangan2}")
print(f"Hasil Perkalian adalah : {bilangan1 * bilangan2}")
print(f"Hasil Pembagian adalah : {bilangan1 / bilangan2}")
print(f"Hasil Modulo adalah : {bilangan1 % bilangan2}")
print(f"Hasil Pangkat adalah : {bilangan1 ** bilangan2}")
print(f"Hasil Pembagian Bulat adalah : {bilangan1 // bilangan2}")

print("-----------Pembatas, berikut adalah operator perbandingan-------------") 
#Akan mengeluarkan Hasil True atau False

print(f"Apakah {bilangan1} lebih besar dari {bilangan2} : {bilangan1 > bilangan2}")
print(f"Apakah {bilangan1} lebih kecil dari {bilangan2} : {bilangan1 < bilangan2}")
print(f"Apakah {bilangan1} lebih besar dari atau sama dengan {bilangan2} : {bilangan1 >= bilangan2}")
print(f"Apakah {bilangan1} lebih kecil dari atau sama dengan {bilangan2} : {bilangan1 <= bilangan2}")
print(f"Apakah {bilangan1} sama dengan {bilangan2} : {bilangan1 == bilangan2}")
print(f"Apakah {bilangan1} tidak sama dengan {bilangan2} : {bilangan1 != bilangan2}")

print("---------- Pembatas, berikut adalah operasi logika --------------") 

#Operator Logika itu membandingkan antara 2 kondisi nilai true or false... ada 3 Operator: AND, OR, dan NOT 
#Operator AND : Jika kedua kondisi bernilai True maka menghasilkan True, Jika tidak maka akan False
#Operator OR : Jika salah satu kondisi bernilai True maka menghasilkan True 

Kondisi1 = True
Kondisi2 = True

print(f"Operator logika AND : {Kondisi1 and Kondisi2}")
print(f"Operator logika OR : {Kondisi1 or Kondisi2}")
print(f"Operator logika NOT : {not Kondisi1}")

print("-------------Pembatas--------------")

umur = 25
punya_ktp = True
print(umur >= 17 and punya_ktp)  # True
print(umur < 17 or punya_ktp)    # True
print(not punya_ktp)             # False


