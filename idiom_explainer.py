#!/usr/bin/env python3
"""Idiom Explainer - look up English idioms, their meanings and example sentences."""

import argparse
import random

IDIOMS = {
    "break the ice": {
        "meaning": "To ease tension or get a conversation started in a social setting.",
        "example": "He told a joke to break the ice at the start of the meeting."},
    "piece of cake": {
        "meaning": "Something very easy to do.",
        "example": "The exam was a piece of cake after all that revision."},
    "hit the books": {
        "meaning": "To begin studying seriously.",
        "example": "I have finals next week, so I need to hit the books tonight."},
    "under the weather": {
        "meaning": "Feeling slightly ill.",
        "example": "She stayed home because she was feeling under the weather."},
    "once in a blue moon": {
        "meaning": "Very rarely; almost never.",
        "example": "We eat out once in a blue moon — maybe twice a year."},
    "spill the beans": {
        "meaning": "To reveal a secret.",
        "example": "He spilled the beans about the surprise party."},
    "the ball is in your court": {
        "meaning": "It is your turn to act or decide.",
        "example": "I have sent the proposal; now the ball is in your court."},
    "costs an arm and a leg": {
        "meaning": "Very expensive.",
        "example": "That new phone costs an arm and a leg!"},
    "bite the bullet": {
        "meaning": "To face something unpleasant with courage.",
        "example": "I bit the bullet and told my teacher I had lost the book."},
    "let the cat out of the bag": {
        "meaning": "To reveal a secret by accident.",
        "example": "She let the cat out of the bag about the trip."},
    "raining cats and dogs": {
        "meaning": "Raining very heavily.",
        "example": "Take an umbrella — it is raining cats and dogs outside."},
    "on cloud nine": {
        "meaning": "Extremely happy.",
        "example": "She was on cloud nine after winning the competition."},
    "a blessing in disguise": {
        "meaning": "Something that seems bad at first but turns out to be good.",
        "example": "Losing that job was a blessing in disguise — I found a better one."},
    "burn the midnight oil": {
        "meaning": "To work or study late into the night.",
        "example": "He burned the midnight oil to finish his project."},
    "hit the nail on the head": {
        "meaning": "To describe something exactly right.",
        "example": "You hit the nail on the head — that is exactly the problem."},
    "speak of the devil": {
        "meaning": "Said when a person you were just talking about arrives.",
        "example": "Speak of the devil! We were just talking about you."},
    "the best of both worlds": {
        "meaning": "The advantages of two different situations.",
        "example": "Working from home gives me the best of both worlds."},
    "jump on the bandwagon": {
        "meaning": "To join something because it is popular.",
        "example": "Every brand jumped on the bandwagon of short videos."},
    "a piece of the pie": {
        "meaning": "A share of something, especially money or opportunity.",
        "example": "Small shops want a piece of the pie in online sales."},
    "cut corners": {
        "meaning": "To do something cheaply or quickly, skipping quality.",
        "example": "Do not cut corners on safety — do the job properly."},
}


def explain(phrase):
    """Print the meaning and example for one idiom, or None if unknown."""
    key = phrase.strip().lower()
    entry = IDIOMS.get(key)
    if not entry:
        print(f"Unknown idiom: '{phrase}'")
        return False
    print(f"\nIdiom: {key}")
    print(f"Meaning: {entry['meaning']}")
    print(f"Example: {entry['example']}")
    return True


def search(keyword):
    """List idioms whose text contains the keyword."""
    keyword = keyword.lower()
    matches = [k for k in IDIOMS if keyword in k or keyword in IDIOMS[k]["meaning"].lower()]
    if not matches:
        print(f"No idioms found for '{keyword}'.")
        return []
    print(f"\nIdioms matching '{keyword}':")
    for item in matches:
        print(f"  - {item}")
    return matches


def demo():
    print("=== Idiom Explainer (demo) ===")
    explain("break the ice")
    explain("piece of cake")
    search("secret")
    print(f"\nTotal idioms in the collection: {len(IDIOMS)}")


def interactive():
    print("=== Idiom Explainer ===")
    print("Commands: type an idiom, 'search <word>', 'random', 'list', or 'quit'.")
    while True:
        command = input("\n> ").strip()
        if command.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        if command.lower() == "list":
            for item in sorted(IDIOMS):
                print(f"  - {item}")
            continue
        if command.lower() == "random":
            explain(random.choice(list(IDIOMS)))
            continue
        if command.lower().startswith("search "):
            search(command[7:])
            continue
        if command:
            explain(command)


def main():
    parser = argparse.ArgumentParser(description="Explain English idioms.")
    parser.add_argument("idiom", nargs="?", help="idiom to explain")
    parser.add_argument("--demo", action="store_true", help="run a non-interactive demo")
    args = parser.parse_args()
    if args.demo:
        demo()
    elif args.idiom:
        explain(args.idiom)
    else:
        interactive()


if __name__ == "__main__":
    main()
