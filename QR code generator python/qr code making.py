import qrcode

URL = input("Enter the url to generate qr code:").strip()

yesorno = input("do you want a customized color for your qr code? (yes/no):").strip().lower()

while (yesorno not in ["yes", "no"]):
    print("Error: Invalid input. Please enter 'yes' or 'no'.")
    yesorno = input("Do you want custom colors? (yes/no): ").strip().lower()
    
if yesorno == "yes":
        back = input("Enter your background color for qr code:").strip()
        fill = input("enter your fill color for qr code:").strip()
else:
        back = "white"
        fill = "black"

file_path = "qr_code.png" 

qr = qrcode.QRCode(
version = 1,
error_correction = qrcode.constants.ERROR_CORRECT_H,
border = 4,
box_size = 10
)

qr.add_data(URL)
qr.make(fit=True)

while True:
    try:
        img = qr.make_image(
            back_color=back,
            fill_color=fill
        )
        break 
    except ValueError:
        print("Error: Invalid color value. Please enter a valid color name or hex code next time.")
        back = input("Enter your background color for qr code:").strip()
        fill = input("enter your fill color for qr code:").strip()

img.save(file_path)

print("your code has been generated. Please check the file path:", file_path)


