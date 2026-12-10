def find_winner(bids):
    highest_bid =0
    winner = " "
    for name, bid in bids.items():
        if bid > highest_bid:
            highest_bid = bid
            winner = name

    return winner, highest_bid

bids = {}
    
while True:
            name = input("Enter your name: ")
            bid = int(input("Enter your bid: $ "))
            bids[name] = bid
            more = input("Are there any other bidders? Type 'yes' or 'no': ")
            if more.lower() == 'no':
                break
            winner, highest_bid = find_winner(bids)

            print(f"The winner is {winner} with a bid of ${highest_bid}")
