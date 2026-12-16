# Cup Sort Experiment

Prepared for ELEC 870: Human Robot Interaction @ Queen's University \
By Jai Moraes

## Robot Details and Assembly
You will need:
- 3D Printer, with ~200g of filament (Tested using Blue PLA)
- M3 Machine Screws, Nuts, and Washers:
- - 2x M3x20mm
- - 14x M3x12mm
- - 16x M3 Washer
- - 16x M3 Hex Nut
- [A kit of MG996R Servo Motors from Miuzei, which should come with their own mounting hardware](amazon.ca/dp/B0BZ4NT2JC?ref=ppx_yo2ov_dt_b_fed_asin_title)
- USB Webcam
- Raspberry Pi 5, preferably on Ubuntu
- Raspberry Pi 5 Power Supply
- 5V Power Supply, preferably at least 2-3A capable
- Wires & Tools


[You can find files for the corresponding robot linkages, and the assembly here.](https://cad.onshape.com/documents/d609303a984ce1452c40e397/w/fbd14b64c65eb67a07b2fec5/e/b9dde51b47bbabe5323c32e7?renderMode=0&uiState=6b21e4a62921940766df18a2)\
Gaps in the assembly indicate where you need to place the servo mounting hardware.Use the provided machine screw to fix the plastic mounting hardware, and use the silver screws to attach to the holes in the printed parts. For the first linkage servo, attach its holder to the base servo before putting the linkage servo on. 

For the electrical assembly, power the servos off their separate power supply and attach their ground to that of the pi's. Connect the control pins as follows:
- Base Servo to GPIO17
- Link 1 to GPIO12
- Link 2 to GPIO13
- End Effector to GPIO19
  
[A simple wiring diagram is available here.](https://drive.google.com/file/d/1AsrXXFBWdz0sbaHP1AkcQTsxBnES6dWE/view?usp=sharing)


## Running the Code
1. Download this repo onto your compute platform (Raspberry Pi 5), using git clone or by transferring all files over
2. Ensure you have a Python3 installation with `PySide6, opencv2, numpy` installed. Make sure your `gpiozero` and dependencies are installed on your pi5 as well.
3. Connect your webcam.
4. Run `python3 main.py` in a terminal window on the main computer, ensuring 
