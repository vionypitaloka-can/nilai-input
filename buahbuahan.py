buah_yang_tersedia = ['jeruk', 'mangga', 'semangka']
buah_yang_dicari = input ('Masukan nama buah dalam huruf kecil:')
if (buah_yang_dicari in buah_yang_tersedia):
    print('buah yang anda cari tersedia')
else:
    print('buah yang anda cari tidak tersedia')