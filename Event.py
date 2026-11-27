import sys

def calculate_fee(category, participants):
    if category == "student":
        return 500 * participants
    elif category == "faculty":
        return 1000 * participants
    elif category == "industry":
        return 1500 * participants
    else:
        return 0

if __name__ == "__main__":
    name = sys.argv[1]
    category = sys.argv[2].lower()
    participants = int(sys.argv[3])

    total = calculate_fee(category, participants)

    print("Participant Name:", name)
    print("Registration Category:", category)
    print("Number of Participants:", participants)
    print("Total Registration Fee:", total)
