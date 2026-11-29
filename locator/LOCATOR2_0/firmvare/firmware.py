import usb.core
import usb.util
import datetime
import time
from pathlib import *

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
        if dev is None:
            self.log("Устройство не обнаружено, попытка загрузить прошивку в fx2lp", "INIT", level = 2)
            self.load_firmware()
            self.log("Попытка повторного подключения", "INIT", level=2)
            dev = usb.core.find(idVendor=self.vid, idProduct=self.pid)  # Поиск устройства
            if dev is None:
                self.log("Устройство FX2LP не найдено. ", "INIT", level=5)
        self.dev = dev
        print(MIR)
        print()
        print(BURAN)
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
            raise ValueError()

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


if __name__ == "__main__":
    locator = Locator()
