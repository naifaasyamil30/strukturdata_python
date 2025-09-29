import os
from queue import LifoQueue
from collections import deque

print()
MaxSize = int(input('Masukkan Jumlah data yang ingin ditambah: '))

DequeStack = deque()
LifoStack = LifoQueue(maxsize=MaxSize)

cek = True

while cek:
    os.system('cls')
    print('-Masukkan Pilihan anda-')
    print(' 1. Stack dengan Deque')
    print(' 2. Stack dengan LifoQueue')
    print(' 0. Keluar')

pil = int(input('Masukan pilihan anda: '))

if pil == 1:
    os.system('cls')
    i = 1
    temp = True
    while temp:
        print()
        print('-Masukkan pilihan anda-')
        print(' 1. Tambah data dengan Deque')
        print(' 2. Hapus data Deque')
        print(' 3. Tampil data Deque')
        print(' 4. Jumlh data Deque')
        print(' 0. Keluar')
        pilMenu = int(input('Nasukkan pilihan anda: '))
        print()

        if pilMenu == 1:
            if len(DequeStack) <= MaxSize:
                while i <= MaxSize:
                    item = input(f'Masukkan data ke-{i}: ')
                    DequeStack.append(item)
                    i+=1
                else:
                    print('Data tidak bisa ditambah. Stack sudah penuh!!')
            elif pilMenu == 2:
                if len(DequeStack) != 0:
                    print(f'Elemen terakhir: {DequeStack.pop()} telah dihapus')
                else:
                    print('Stack kosong. Tidak ada elemen untuk dihampus!!')
            elif pilMenu == 3:
                print('Data dalam Stack adalah: ')
                print(DequeStack)
            elif pilMenu == 4:
                print(f'Jumlah data dalam Stack = {len(DequeStack)}')
            else:
                pilMenu = False
                break
        elif pil == 2:
            os.system('cls')
            temp = True
            while temp:
                print()
                print('-Masukkan pilihan anda-')
                print(' 1. Tambah data dengan Lifo Queue')
                print(' 2. Hapus data LifoQueue')
                print(' 3. Tampil data LifoQueue')
                print(' 4. Jumlah data LifoQueue')
                print(' 0. Keluar')
                pilMenu = int(input('masukkan pilihan anda: '))
                if pilMenu == 1:
                    if LifoStack.qsize()==0:
                        i = 1
                    else:
                        i = LifoStack.qsize() + 1
                    if LifoStack.full() == False:
                        while i <= MaxSize:
                            item = input(f'Masukkan data ke-{i}: ')
                            LifoStack.put(item)
                            i+=1
                        i=1 # reset counter
                    else:
                        print('Data tidak bisa ditambah. Stack sudah penuh! ')
                elif pilMenu == 2:
                    if LifoStack.empty() == False:
                        print(f'Elemen terakhir: {LifoStack.get} telah dihapus')
                    else:
                        print('Stack kosong. Tidak ada elemen untuk dihapus!!')
                elif pilMenu == 3:
                    isi = list(LifoStack.queue)
                    print('Data dalam Stack adalah: ')
                    print(isi)
                elif pilMenu == 4:
                    print(f'Jumlah data dalam Stack = {LifoStack.qsize()}')
                else:
                    pilMenu = False
                    break
        elif pil == 0:
            pil = False
            break
        else:
            print('Pilihan tidak ada')