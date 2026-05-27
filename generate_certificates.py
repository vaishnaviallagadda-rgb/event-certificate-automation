import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import os
print(os.path.exists("fonts/Tangerine-Regular.ttf"))

# Load participant data
data = pd.read_excel("participants.xlsx")

# convert Date column to datetime
data['Date'] = pd.to_datetime(data['Date'])

# Create output folder if not exists
os.makedirs("certificates", exist_ok=True)

# Load certificate template
template = Image.open("certificate_template.png")

# Get template width (needed for centering)
template_width = template.width

# Load font (change path if needed)
font_name = ImageFont.truetype("fonts/Tangerine-Regular.ttf", 80)
font_workshop = ImageFont.truetype("fonts/Roboto-Bold.ttf", 40)
font_date_reg_id = ImageFont.truetype("fonts/OpenSans-Regular.ttf", 20)

def draw_centered(draw, text, font, y_position, color="black"):
    """Draw text centered horizontally"""   #Now we only control the vertical position (y). Python automatically calculates x.
    text_width = draw.textlength(text, font=font)
    x_position = (template_width - text_width) / 2
    draw.text((x_position, y_position), text, fill=color, font=font)


for index, row in data.iterrows():    # core automation 

    # Copy template
    certificate = template.copy()

    draw = ImageDraw.Draw(certificate)

    name = str(row['Name']).strip()     # This prevents filenames like: "John_Doe ".png
    workshop = str(row['Workshop name']).strip()
    reg_id = str(row['Reg. ID']).strip()
    date = row['Date'].strftime("%d %B %Y")

    # Coordinates (you will adjust these)
    '''
    name_position = (900, 500) - but different names have different lenghts- so try to center the name automatically
    name_position = (900, 500)
    workshop_position = (850, 650)
    date_position = (850, 750)
    regid_position = (850, 850)


    # Write text on certificate
    draw.text(name_position, name, fill="black", font=font_name)
    draw.text(workshop_position, workshop, fill="black", font=font_workshop)
    draw.text(date_position, f"Issued: {date}", fill="black", font=font_date_reg_id)
    draw.text(regid_position, f"Reg. ID: {reg_id}", fill="black", font=font_date_reg_id)

    '''
    # Draw centered text
    draw_centered(draw, name, font_name,600)
    draw_centered(draw, workshop, font_workshop, 800, color=(33,147,210))
    #draw_centered(draw, f"Issued: {date}", font_date_reg_id, 750)
    #draw_centered(draw, f"Reg. ID: {reg_id}", font_date_reg_id, 820)
    draw.text((1180, 1230),date,fill="black",font=font_date_reg_id)
    draw.text((1180, 1265),reg_id,fill="black",font= font_date_reg_id)


    # Save certificate
    filename = name.replace(" ", "_") + ".png"
    certificate.save(f"certificates/{filename}")

print("All certificates generated successfully!")

