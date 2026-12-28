print("===== Kalkulator Luas Permukaan & Volume Kubus =====")

sisi = float(input("Masukkan panjang sisi kubus: "))
luas_permukaan = 6 * sisi ** 2
print(f"Luas permukaan kubus dengan sisi {sisi} adalah {luas_permukaan}")
volume = sisi ** 3
print(f"Volume kubus dengan sisi {sisi} adalah {volume}")


print("===== Kalkulator Luas Lingkaran =====")
jari_jari = int(input("Masukan Nilai Jari-Jari : "))
phi = 3.14 

luasLingkaran = phi * jari_jari**2 
print(f"Luas Lingkaran Dengan Jari-Jari {jari_jari} adalah : {luasLingkaran}")


print("===== Kalkulator Volume & Luas Permukaan Kerucut =====")
tinggi = float(input("Masukkan tinggi kerucut: "))
luasAlasKerucut = phi * jari_jari**2 
volumeKerucut = (1/3) * luasAlasKerucut * tinggi
print(f"Volume kerucut dengan jari-jari {jari_jari} dan tinggi {tinggi} adalah {volumeKerucut}")

luasSelimutKerucut = phi * jari_jari * (jari_jari**2 + tinggi**2)**0.5
luasPermukaanKerucut = luasAlasKerucut + luasSelimutKerucut
print(f"Luas permukaan kerucut dengan jari-jari {jari_jari} dan tinggi {tinggi} adalah {luasPermukaanKerucut}")