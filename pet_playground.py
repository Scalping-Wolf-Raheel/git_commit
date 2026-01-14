#!/usr/bin/env python3
"""
Pet Playground Simulator
A delightful surprise feature inspired by playful pets!
"""

import random
import time
import sys


class PetPlayground:
    def __init__(self):
        self.dog_moods = ["excited", "playful", "happy", "energetic"]
        self.cat_moods = ["curious", "playful", "mischievous", "content"]
        self.toys = ["🎾 tennis ball", "🪶 feather toy", "🧶 yarn ball", "🦴 bone"]

        self.dog_actions = [
            "wags tail enthusiastically",
            "bounces around excitedly",
            "does a playful bow",
            "spins in circles",
            "barks happily"
        ]

        self.cat_actions = [
            "pounces on the toy",
            "does a cute wiggle dance",
            "bats at the toy with paws",
            "jumps high in the air",
            "meows softly"
        ]

    def animate_text(self, text, delay=0.03):
        """Animate text printing character by character"""
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

    def show_scene(self):
        """Display the pet playground scene"""
        dog = """
        🐕 Golden Retriever
           \\___/
          (o o)
         /  ▼  \\
        /|     |\\
         |     |
         | | | |
        """

        cat = """
        🐱 Playful Kitten
           /\\_/\\
          ( o.o )
           > ^ <
          /|   |\\
         (_|   |_)
        """

        print("\n" + "="*50)
        print("🌟  WELCOME TO THE PET PLAYGROUND!  🌟")
        print("="*50)
        print(dog)
        print(cat)
        print("="*50 + "\n")

    def play_session(self):
        """Simulate a play session between dog and cat"""
        toy = random.choice(self.toys)
        dog_mood = random.choice(self.dog_moods)
        cat_mood = random.choice(self.cat_moods)

        self.animate_text(f"\n🎮 A wild {toy} appears!")
        time.sleep(0.5)

        self.animate_text(f"🐕 Dog is feeling {dog_mood}...")
        time.sleep(0.3)
        dog_action = random.choice(self.dog_actions)
        self.animate_text(f"   → Dog {dog_action}!")
        time.sleep(0.5)

        self.animate_text(f"🐱 Cat is feeling {cat_mood}...")
        time.sleep(0.3)
        cat_action = random.choice(self.cat_actions)
        self.animate_text(f"   → Cat {cat_action}!")
        time.sleep(0.5)

        # Random interaction outcomes
        outcomes = [
            "They both chase the toy together! 💫",
            "They tumble around playfully! 🌪️",
            "They take turns with the toy nicely! 🤝",
            "They get tired and take a nap together! 😴",
            "They start a friendly game of tag! 🏃",
        ]

        outcome = random.choice(outcomes)
        self.animate_text(f"\n✨ {outcome}\n")

    def generate_surprise_fact(self):
        """Share a fun pet fact"""
        facts = [
            "🐕 Dogs can learn over 1000 words!",
            "🐱 Cats spend 70% of their lives sleeping!",
            "🐕 A dog's sense of smell is 10,000 times stronger than humans!",
            "🐱 Cats have a unique nose print, just like human fingerprints!",
            "🐕🐱 Dogs and cats can become best friends despite the old rivalry myth!",
            "🐕 Dogs dream just like humans do!",
            "🐱 A group of cats is called a 'clowder'!",
            "🐕 The Labrador Retriever has been the most popular dog breed for 30+ years!",
        ]

        print("\n" + "🎁 SURPRISE PET FACT! 🎁".center(50))
        print("-" * 50)
        fact = random.choice(facts)
        self.animate_text(fact, delay=0.02)
        print("-" * 50 + "\n")

    def run(self):
        """Main playground loop"""
        self.show_scene()

        print("Watch the adorable interactions between Dog and Cat!\n")

        while True:
            try:
                self.play_session()

                # Random chance to show a surprise fact
                if random.random() < 0.3:
                    self.generate_surprise_fact()

                response = input("🎮 Watch another play session? (yes/no): ").strip().lower()
                if response not in ['yes', 'y']:
                    break

            except KeyboardInterrupt:
                print("\n\n👋 Thanks for visiting the Pet Playground!")
                break

        print("\n" + "="*50)
        self.animate_text("🌟 Come back soon! The pets will miss you! 🐕🐱")
        print("="*50 + "\n")


def main():
    """Entry point for the Pet Playground"""
    playground = PetPlayground()
    playground.run()


if __name__ == "__main__":
    main()
