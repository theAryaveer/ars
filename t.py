import random
import numpy as np
from datetime import datetime, timedelta
import cities
from PIL import Image, ImageDraw, ImageFont
import barcode
from barcode.writer import ImageWriter
import sam 
import time # Assuming 'sam' contains your classes
barcode_path=None
def generate_barcode(pnr_number):
    # Generate barcode for the PNR number
    barcode_format = barcode.get_barcode_class('code128')
    my_barcode = barcode_format(pnr_number, writer=ImageWriter())
    barcode_path = "generated_barcode12.png"
    my_barcode.save(barcode_path)
    return barcode_path
    time.sleep(10)
def generate_boarding_pass_image(reservation):
    # Create an image with background color
    img_width, img_height = 1000, 400
    img = Image.new('RGB', (img_width, img_height), color=(176, 225, 245))
    d = ImageDraw.Draw(img)
    
    # Load a font
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except IOError:
        font = ImageFont.load_default()
    
    # Draw the text
    d.text((200, 10), "_________________________________________________________________________", fill=(0, 0, 0), font=font)
    d.text((200, 40), "                        Indian Airlines               Boarding Pass  ", fill=(0, 0, 0), font=font)
    d.text((200, 70), "_________________________________________________________________________", fill=(0, 0, 0), font=font)
    d.text((200, 100), f"             {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", fill=(0, 0, 0), font=font)
    d.text((200, 130), "_________________________________________________________________________", fill=(0, 0, 0), font=font)
    d.text((200, 160), f"             Name of passenger: {reservation.fname} {reservation.lname}      Seat Number: {reservation.seat_number}    ", fill=(0, 0, 0), font=font)
    d.text((200, 190), f"             Gate Number: {reservation.gate_number}                          Class: {reservation.class1}      ", fill=(0, 0, 0), font=font)
    d.text((200, 220), f"             Flight from {reservation.origin} ({reservation.airname1})", fill=(0, 0, 0), font=font)
    d.text((200, 250), f"             to {reservation.destination} ({reservation.airname2})", fill=(0, 0, 0), font=font)
    d.text((200, 280), f"             Departure Time: {reservation.departure_time}   ", fill=(0, 0, 0), font=font)
    d.text((200, 310), f"             Arrival Time: {reservation.arrival_time}   ", fill=(0, 0, 0), font=font)
    d.text((200, 340), f"             PNR Number: {reservation.pnr_number}   ", fill=(0, 0, 0), font=font)
    d.text((200, 370), "_________________________________________________________________________", fill=(0, 0, 0), font=font)
    
    # Generate and add the barcode
    barcode_path = generate_barcode(reservation.pnr_number)
    barcode_image = Image.open(barcode_path)
    barcode_image = barcode_image.rotate(90, expand=True)  # Rotate barcode to vertical
    barcode_image = barcode_image.resize((150, img_height - 50))  # Resize barcode
    img.paste(barcode_image, (20, 20))  # Position barcode image on the left side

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
