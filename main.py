import random
import numpy as np
from datetime import datetime, timedelta
import cities
from PIL import Image, ImageDraw, ImageFont
import qrcode
import sam

def generate_qr_code(pnr_number):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(pnr_number)
    qr.make(fit=True)
    
    qr_img = qr.make_image(fill='black', back_color='white')
    qr_path = "generated_qr_code.png"
    qr_img.save(qr_path)
    return qr_path

def draw_text(draw, text, position, font, bold=False):
    # Draw the text multiple times with slight offsets to create a bold effect
    if bold:
        for offset in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:
            draw.text((position[0] + offset[0], position[1] + offset[1]), text, font=font, fill=(0, 0, 0))
    draw.text(position, text, font=font, fill=(0, 0, 0))

def generate_boarding_pass_image(reservation):
    img_width, img_height = 1000, 400
    img = Image.new('RGB', (img_width, img_height), color=(176, 225, 245))
    d = ImageDraw.Draw(img)
    
    # Load fonts
    try:
        font = ImageFont.truetype("arial.ttf", 20)
        bold_font = ImageFont.truetype("arialbd.ttf", 20)  # Use Arial Bold font if available
    except IOError:
        font = ImageFont.load_default()
        bold_font = font  # Fallback to default font if bold font not available
    
    # Draw the text
    draw_text(d, "_________________________________________________________________________", (200, 10), font)
    draw_text(d, "                        SHARMA AIRLINES               BOARDING PASS  ", (200, 40), bold_font, bold=True)
    draw_text(d, "_________________________________________________________________________", (200, 70), font)
    draw_text(d, f"             {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", (200, 100), font)
    draw_text(d, "_________________________________________________________________________", (200, 130), font)
    draw_text(d, f"             Name of passenger: {reservation.fname} {reservation.lname}      Seat Number: {reservation.seat_number}    ", (200, 160), font)
    draw_text(d, f"             Gate Number: {reservation.gate_number}                          Class: {reservation.class1}      ", (200, 190), font)
    draw_text(d, f"             Flight from {reservation.origin} ({reservation.airname1})", (200, 220), font)
    draw_text(d, f"             to {reservation.destination} ({reservation.airname2})", (200, 250), font)
    draw_text(d, f"             Departure Time: {reservation.departure_time}   ", (200, 280), font)
    draw_text(d, f"             Arrival Time: {reservation.arrival_time}   ", (200, 310), font)
    draw_text(d, f"             PNR Number: {reservation.pnr_number}   ", (200, 340), font)
    draw_text(d, "_________________________________________________________________________", (200, 370), font)
    
    # Generate and add the QR code
    qr_path = generate_qr_code(reservation.pnr_number)
    qr_image = Image.open(qr_path)
    qr_image = qr_image.resize((150, 150))  # Resize QR code
    img.paste(qr_image, (20, 20))  # Position QR code image on the left side

    # Save the image
    img.save('boarding_pass.png')

# Number of unique airports
num_airports = len(cities.airports_in_india)

# Generate random durations for flights (in hours)
durations = np.random.randint(1, 7, size=(num_airports, num_airports))

# Create a reservation system
reservation_system = sam.Reservation(cities.airports_in_india, durations)

# Example usage of the reservation system
reservation_system.oneWay()

# Generate the boarding pass image
generate_boarding_pass_image(reservation_system)
