# 5-m
class Mashina:
    def start(self):
        print("Mashina ishga tushdi")

    def drive(self):
        self.start()
        print("mashina harakatlandi")

    def stop(self):
        self.drive()
        print("Mashina to'xtadi")

m1 = Mashina()
m1.start()
print("-----------")
m1.drive()
print("-----------")
m1.stop()

# 6-m
class Telefon:
    def yoq(self):
        print("Telefon yoqildi")

    def qongiroq(self):
        self.yoq()
        print("Qo'ngiroq qilinyabdi")

    def ochir(self):
        self.qongiroq()
        print("Telefon yopildi")

t1 = Telefon()
t1.yoq()
print("-----------")
t1.qongiroq()
print("-----------")
t1.ochir()
