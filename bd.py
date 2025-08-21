import sys
import time
from datetime import datetime
from colorama import init, Fore, Style

init(autoreset=True)

def slow_type(text, color=Fore.WHITE, speed=0.03, end='\n'):
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(speed)
    print(end=end, flush=True)

def animate_hearts():
    heart_art = [
        "  ♥     ♥     ♥",
        "    ♥     ♥",
        "  ♥     ♥     ♥",
        "     ♥  ♥",
        "  ♥      ♥      ♥"
    ]
    for _ in range(2):
        for line in heart_art:
            print(Fore.RED + line)
            time.sleep(0.2)
        print("\033[F" * len(heart_art), end="")  # Moves cursor up

def prescription_card(name, from_name):
    today = datetime.now().strftime("%B %d, %Y")
    
    slow_type("╔════════════════════════════════════════════════╗", Fore.CYAN, 0.002)
    slow_type("║           ♥ Birthday Prescription ♥           ║", Fore.MAGENTA, 0.01)
    slow_type("╠════════════════════════════════════════════════╣", Fore.CYAN, 0.002)
    slow_type(f"║ Patient Name   : {Fore.YELLOW}{name}", Fore.CYAN, 0.01)
    slow_type(f"║ Date           : {Fore.YELLOW}{today}", Fore.CYAN, 0.01)
    slow_type("╠════════════════════════════════════════════════╣", Fore.CYAN, 0.002)
    slow_type("║ Rx:                                            ", Fore.LIGHTBLUE_EX, 0.01)
    slow_type("║   - 1 tablet Smile (every morning)", Fore.GREEN, 0.01)
    slow_type("║   - 2 teaspoons Laughter (after every meal)", Fore.GREEN, 0.01)
    slow_type("║   - 3 drops of Love (as needed)", Fore.GREEN, 0.01)
    slow_type("║   - 1 injection of Dreams (at bedtime)", Fore.GREEN, 0.01)
    slow_type("╠════════════════════════════════════════════════╣", Fore.CYAN, 0.002)
    slow_type("║ Special Instructions:                         ", Fore.LIGHTBLUE_EX, 0.01)
    slow_type("║   • Avoid stress and sadness                  ", Fore.WHITE, 0.01)
    slow_type("║   • Take with unlimited hugs and kisses       ", Fore.WHITE, 0.01)
    slow_type("║   • Keep away from negativity                 ", Fore.WHITE, 0.01)
    slow_type("║   • Refills: Unlimited (by your favorite person)", Fore.WHITE, 0.01)
    slow_type("╠════════════════════════════════════════════════╣", Fore.CYAN, 0.002)
    slow_type("║ Side Effects:                                ", Fore.LIGHTBLUE_EX, 0.01)
    slow_type("║   • Uncontrollable happiness                 ", Fore.RED, 0.01)
    slow_type("║   • Excessive blushing                       ", Fore.RED, 0.01)
    slow_type("║   • Heart fluttering                         ", Fore.RED, 0.01)
    slow_type("║   • Feeling loved (guaranteed)               ", Fore.RED, 0.01)
    slow_type("╚════════════════════════════════════════════════╝", Fore.CYAN, 0.002)
    print()
    animate_hearts()
    slow_type(
        f"Happy Birthday, {name}!\nWishing you a healthy dose of love, happiness, and unforgettable moments.",
        Fore.YELLOW, 0.05
    )
    slow_type(
        f"You’re my favorite person—prescribed by love, approved by {from_name} ♥",
        Fore.MAGENTA, 0.05
    )
    animate_hearts()

# Replace with your names
prescription_card("Your Fav Person's Name", "Your Name")
