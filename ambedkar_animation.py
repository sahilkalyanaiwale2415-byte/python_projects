import time
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# ASCII art of Dr. B.R. Ambedkar with detailed face and turban
detailed_face = [
    "                    .--------------------------------------------.                    ",
    "                  .'  ****************************************  '.                  ",
    "                 / ********************************************  \\                 ",
    "                | ********************************************* |                  ",
    "                | ********************************************* |                  ",
    "                | ********************************************* |                  ",
    "                 \\ *******************************************  /                  ",
    "                  '.****************************************..'                   ",
    "                    '------------------------------------------'                    ",
    "                               |        ==========        |                         ",
    "                              /|        ==========        |\\                        ",
    "                             / |        ||      ||        | \\                       ",
    "                            /  |        ||  __  ||        |  \\                      ",
    "                           |   |        || |  | ||        |   |                     ",
    "                           |   |        || |__| ||        |   |                     ",
    "                           |   |        ||      ||        |   |                     ",
    "                           |   |        ||  ()  ||        |   |                     ",
    "                           |   |        ||  ()  ||        |   |                     ",
    "                           |   |        ||      ||        |   |                     ",
    "                           |   |        ||  ||  ||        |   |                     ",
    "                           |   |        ||  ||  ||        |   |                     ",
    "                           |   |        ||__||__||        |   |                     ",
    "                            \\  |           ||  ||         |  /                      ",
    "                             \\ |           ||  ||         | /                       ",
    "                              \\|           ||  ||         |/                        ",
    "                               |          '--------'      |                         ",
    "                               |        /            \\     |                         ",
    "                               |       |   *  *  *  *   |   |                         ",
    "                               |       |  *  *  *  *  *  |   |                         ",
    "                               |        \\  *  *  *  *  /    |                         ",
    "                                \\        '----------'     /                          ",
    "                                 \\                       /                           ",
    "                                  \\                     /                            ",
    "                                   \\                   /                             ",
    "                                    \\                 /                              ",
    "                                     \\               /                               ",
    "                                      \\             /                                ",
    "                                       \\___________/                                 ",
]

def animate():
    clear_screen()
    print("\n" * 2)
    print("=" * 70)
    print("         TRIBUTE TO DR. B.R. AMBEDKAR   ".center(70))
    print("            Father of the Indian Constitution".center(70))
    print("=" * 70)
    print()
    
    # Title animation
    print("\n")
    print("              BUILDING THE PORTRAIT...".center(50))
    time.sleep(1)
    clear_screen()
    
    print("\n" * 2)
    print("=" * 70)
    print("         TRIBUTE TO DR. B.R. AMBEDKAR   ".center(70))
    print("            Father of the Indian Constitution".center(70))
    print("=" * 70)
    print()
    
    # Animate face appearing line by line
    for i, line in enumerate(detailed_face):
        print(line)
        time.sleep(0.06)
    
    time.sleep(0.5)
    
    # Show blinking effect message
    print("\n")
    print("              The wise eyes that shaped India's future...".center(50))
    time.sleep(1)
    
    # Scrolling stars
    print("\n" * 2)
    print("* " * 35)
    time.sleep(0.3)
    print()
    
    # Quote animation
    print("\n")
    quote = '"EQUALITY IS THE SOUL OF CASTE"'
    print("        " + quote.center(50))
    time.sleep(0.3)
    print("              - Dr. B.R. Ambedkar")
    
    print("\n")
    time.sleep(1)
    print("* " * 35)
    print()
    
    # Info with delays
    info = [
        "  BIRTH: 14 April 1891 - Mhow, Madhya Pradesh",
        "  DEATH: 6 December 1956 - New Delhi",
        "  KNOWN FOR: Architect of the Indian Constitution",
        "  CHAMPION: Social Justice & Human Rights",
    ]
    
    for line in info:
        print(line)
        time.sleep(0.4)
    
    print()
    print("* " * 35)
    print()
    
    # Animated tribute text
    tribute = "* JAI BHIM *"
    for _ in range(3):
        for i in range(len(tribute) + 1):
            print("\r" + " " * 40 + "\r" + tribute[:i], end='', flush=True)
            time.sleep(0.1)
        time.sleep(0.3)
        print()
    
    print("\n" * 2)
    print("=" * 70)
    print("              THANKS FOR WATCHING!   ".center(70))
    print("=" * 70)
    print()

def main():
    try:
        animate()
        
        while True:
            print("\n> Press ENTER to watch again or 'q' to quit: ", end='')
            choice = input().strip().lower()
            if choice == 'q':
                print("\nTribute complete! Remember the legacy of Dr. B.R. Ambedkar!\n")
                break
            animate()
    except KeyboardInterrupt:
        print("\n\nAnimation stopped. JAI BHIM!\n")

if __name__ == "__main__":
    main()
