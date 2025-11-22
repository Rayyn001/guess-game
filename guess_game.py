
import random

welcome_massage = "halo selamat datang"
ibram_posisi = random.randint(1,4)


print("*************************************")
print(f"********{welcome_massage}*********")
print("************************************")

nama_user = input("masukan nama kamu: ")

print(f'''halo selamat datang {nama_user}! coba perhatikan kotak di bawah ini
                
                          |_| |_| |_| |_|
      ''')

pilihan_user = int(input("menurut kamu dimana ibram berada? [1 / 2 / 3 / 4] "))


konfirmasi = input(f"apakah kamu yakin pilihihan kamu adlah {pilihan_user} [y/n]:")
print()
if konfirmasi == "no":
      print("kembali ke awal!")
      exit()
elif konfirmasi == "yes":
    if pilihan_user == ibram_posisi:
      print(f"selamat {nama_user} kamu menang, posisi ibram ada di kotak nomor {ibram_posisi} danra kamu menjawab {pilihan_user}.")
    else:
      print(f"maaf kamu kalah, ibram bukan berada di situ tapi berada di kotak nomor {ibram_posisi} sedangkan kamu menjawab di {pilihan_user}. ")

else:
    print("game berakhir")
    exit()

# # buah = ["durian", "nanas", "apel"]

# # buah.append("pisang")
# # buah.append("semangka")

# # print(buah[2 // 2])

# import math
# from turtle import * 

# def hearta(k):
#     return 15*math.sin(k)**3

# def heartb(k):
#     return 12*math.cos(k)-5*\
#     math.cos(2*k)-2*\
#     math.cos(3*k)-\
#     math.cos(4*k)
    
# speed(200000)
# bgcolor("black")

# for i in range(6000):
#     goto(hearta(i)*20,heartb(i)*20)
#     for j in range(5):
#         color("red")
#     goto(0,0)
# done()
