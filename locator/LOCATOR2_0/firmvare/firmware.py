import sys

import usb.core
import usb.util
import datetime
import time
from pathlib import *

from matplotlib import pyplot as plt

f = open("imges/MIR.txt","r")
MIR = f.read()
f.close()
f = open("imges/BURAN.txt","r")
BURAN = f.read()
f.close()

class Locator:
    def __init__(self, vid = 0x04B4, pid = 0x1004):
        self.vid = vid
        self.pid = pid
        self.LOG = []

        dev = usb.core.find(idVendor=self.vid, idProduct=self.pid)  # Поиск устройства
        self.dev = dev
        if dev is None:
            self.log("Устройство не обнаружено, попытка загрузить прошивку в fx2lp", "INIT", level = 2)
            self.load_firmware()
            self.log("Попытка повторного подключения", "INIT", level=2)
            dev = usb.core.find(idVendor=self.vid, idProduct=self.pid)  # Поиск устройства
            if dev is None:
                self.log("Устройство FX2LP не найдено. ", "INIT", level=5)
        self.dev = dev


        self.log("Подключение к ep6.0", "Data transfer", level=0)
        ep_in = None
        print(type(dev))
        dev.set_configuration(1)
        cfg = dev.get_active_configuration()
        EP_IN = 0x86
        for alt in range(3):
            try:
                current_intf = usb.util.find_descriptor(cfg, bInterfaceNumber=0, bAlternateSetting=alt)
                # Ищем точку 0x86 с типом Bulk (bmAttributes & 0x03 == 2)
                match_ep = usb.util.find_descriptor(
                    current_intf,
                    custom_match=lambda e: e.bEndpointAddress == EP_IN and (e.bmAttributes & 0x03) == 2
                )
                if match_ep is not None:
                    intf = current_intf
                    ep_in = match_ep
                    # Передаем параметры строго позиционно: (интерфейс, альт-сеттинг)
                    dev.set_interface_altsetting(0, alt)
                    self.log(f"Успешно активирован Alt Setting {alt}, где 0x86 — это Bulk-канал!", "Data transfer", 0)
                    break
            except usb.core.USBError:
                continue

        if ep_in is None:
            self.log("Критическая ошибка: в дескрипторах устройства вообще нет Bulk-точки 0x86!", "INIT", level=2)
        self.ep_in = ep_in

        try:
            usb.util.claim_interface(self.dev, 0)
        except usb.core.USBError:
            pass

        print(MIR)
        print()
        self.log("FX2LP успешно инициализирован ", "INIT", level=1)


    def log(self, text, place, level = 0):
        self.LOG.append((place, time.time(), level,  text, ))
        print(rf"[{datetime.datetime.now()}] <{place}> {text}")


    def load_firmware(self, filename = "firmware.ihx"):
        VID = 0x04B4
        PID = 0x8613

        dev = usb.core.find(idVendor=VID, idProduct=PID)  # Поиск устройства
        if dev is None:
            self.log("Устройство FX2LP не найдено. Проверьте подключение.", "Firmware Loader", level=5)
            return

        self.log("Остановка процессора FX2LP", "Firmware Loader", level=0)
        # Вводим процессор в состояние сброса (reset = 1)
        dev.ctrl_transfer(0x40, 0xA0, 0xE600, 0, b'\x01')

        self.log("Загрузка прошивки", "Firmware Loader", level=0)
        # Открываем файл как обычный текст ("r"), а не бинарник ("rb")
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                # Пропускаем пустые строки и строки, не начинающиеся с двоеточия
                if not line or line[0] != ':':
                    continue

                # Превращаем HEX-строку в массив байтов (без учета двоеточия)
                b = bytes.fromhex(line[1:])

                # Извлекаем длину данных, адрес назначения и тип записи
                length = b[0]
                addr = (b[1] << 8) | b[2]
                record_type = b[3]

                # Тип 0 означает, что в строке лежат полезные данные прошивки
                if record_type == 0:
                    data_chunk = b[4: 4 + length]
                    dev.ctrl_transfer(
                        bmRequestType=0x40,
                        bRequest=0xA0,
                        wValue=addr,
                        wIndex=0x0000,
                        data_or_wLength=data_chunk
                    )

        self.log("Старт процессора FX2LP", "Firmware Loader", level=0)
        # Снимаем сброс (reset = 0) — код начинает выполняться
        dev.ctrl_transfer(0x40, 0xA0, 0xE600, 0, b'\x00')



    def read(self, length=512, timeout = 1000):
            return self.ep_in.read(length, timeout = timeout)

ADC = []
for i in range(8):
    ADC.append([])
if __name__ == "__main__":
    locator = Locator()
    data = []
    t1 = time.time()
    N = 100000
    for i in range(N):
        data.extend(locator.read(512))
    t2 = time.time()
    print(N/(t2-t1)/1024*512)
    k = 0
    prev = data[0]-1
    for i in data:
        if i-prev not in (1, -254):

            k += 1
        prev = i
    print(k, len(data))
    #for i in range(100):
    #    print(data[i])
    '''
    for i in range(512*10000//16):
        for j in range(8):
            ADC[j].append(data[i*16 + j*2+1]*256 + data[i*16 + j*2])
    plt.plot(ADC[0])
    plt.show()
    '''''



