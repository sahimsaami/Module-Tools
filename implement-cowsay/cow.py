import cowsay
import argparse

parser = argparse.ArgumentParser(description="Make animals say things")

parser.add_argument(
    "message",
    nargs="+",
    help="The message to say."
)

parser.add_argument(
    "--animal",
    default="cow",
    choices=cowsay.char_names,
    help="The animal to be saying things."
)

args = parser.parse_args()

message = " ".join(args.message)

animal_func = getattr(cowsay, args.animal)
animal_func(message)
