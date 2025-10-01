import qrcode

#Taking UPI ID AS a input 
upi_id =input("Enter Your UPI ID = ")

#upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

#Defining the payemt URL based on the UPI ID and the payment app
#You can modify these links URLS based on the payment apps you want to support

phonepay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#create QR codes for each payment app

phonepay_qr=qrcode.make(phonepay_url)
paytm_qr=qrcode.make(paytm_url)
google_pay_qr=qrcode.make(google_pay_url)

#Save the QR code to image file

phonepay_qr.save('phonepay_qr.png')
paytm_qr.save('paytm_qr.png')
google_pay_qr.save('google_pay_qr.png')


#Display the QR codes (you may need to install PIL/Pillow library)

phonepay_qr.show()
paytm_qr.show()
google_pay_qr.show()
