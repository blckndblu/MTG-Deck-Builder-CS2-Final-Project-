class Card:

    def __init__(self, card_name, card_type, mana_cost):
        """
        Initializes values for card object from input values.

        :param card_name: Full name of card
        :param mana_cost: Non-converted mana cost of card, including color symbols
        :param card_type: Full type-line of card, excluding super and sub types
        """

        self.name = card_name
        self.type = card_type
        self.cost = mana_cost
        self.cmc = self.convert_mc()

    def __str__(self):
        return f'{self.name};{self.type};{self.cost}'

    def convert_mc(self):
        """
        Converts text form of mana cost (self.cost) into single integer representing
        total (converted) mana cost.
        :return: Converted mana cost of card (int)
        """
        sum = 0
        if len(self.cost) == 0:
            return 0
        else:
            for chr in self.cost:
                if chr in ("W", "U", "B", "R", "G", "C"):
                    sum += 1
                else:
                    print(chr)
                    sum += int(chr)
        return sum




if __name__ == "__main__":
    lightning_bolt = Card("Lightning Bolt", "Instant", "R")
    print(lightning_bolt)
    deadly_dispute = Card("Deadly Dispute","Instant","1B")
    print(deadly_dispute)
    glaring_fleshraker = Card("Glaring Fleshraker", "Creature", "2C")
    print(glaring_fleshraker)
    imskir_iron_eater = Card("Imskir Iron-Eater", "Creature", "6BR")
    print(imskir_iron_eater)