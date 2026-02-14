import os
import sys
import termios
import tty

# Function to capture key presses

def get_key():
    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(sys.stdin.fileno())
        input_char = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
    return input_char

# Game class
class GalaxyWalker:
    def __init__(self):
        self.position = [0, 0]  # Starting position
        self.galaxy_map = self.load_galaxy_map()
        self.story = self.load_story()

    def load_galaxy_map(self):
        return [
            "   A   ",
            "  /|\  ",
            " B | C ",
            "  \|/  ",
            "   D   ",
        ]

    def load_story(self):
        with open('galaxy-story.md', 'r') as file:
            return file.read()

    def display(self):
        os.system('clear')  # Clear console
        print(self.story)
        for line in self.galaxy_map:
            print(line)
        print(f'You are at position: {self.position}')

    def move(self, direction):
        if direction == 'w':
            self.position[0] -= 1  # Move up
        elif direction == 's':
            self.position[0] += 1  # Move down
        elif direction == 'a':
            self.position[1] -= 1  # Move left
        elif direction == 'd':
            self.position[1] += 1  # Move right
        self.display()

    def run(self):
        self.display()  # Initial display
        while True:
            key = get_key()
            if key in ['w', 'a', 's', 'd']:
                self.move(key)
            elif key == '\x1b':  # Exit if ESC is pressed
                break

if __name__ == '__main__':
    game = GalaxyWalker()
    game.run()