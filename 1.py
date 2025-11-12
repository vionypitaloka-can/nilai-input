nilai = int(input('Masukan nilai: '))
usia = int(input('Masukan usia: '))
 
if nilai >= 85:
 
        if (usia < 20):
            print('Selamat adek, kamu lulus!')
        else:
            print('Selamat kakak, kamu lulus!')
else:
    if (usia < 15):
        print('Maaf adek, coba lagi ya!')
    else:
        print('Maaf kakak, coba lagi ya!')
