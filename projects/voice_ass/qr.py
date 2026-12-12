#Building a QRCode Scanner using Python
import pyqrcode
import png
#give your link for which qrcode to be created
link = "https://github.com/Chilukotiphaneswar"
qr = pyqrcode.create(link)
print(qr)
qr.png("qr.png",scale=25)
