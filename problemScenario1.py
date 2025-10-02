class flamesGames:
    def __init__(self, name1, name2):
        self.name1 = name1.replace(" ", "").lower()
        self.name2 = name2.replace(" ", "").lower()

    def compute_remaining_characters(self):
        name1_chars = list(self.name1)
        name2_chars = list(self.name2)

        for char in name1_chars[:]:
            if char in name2_chars:
                name1_chars.remove(char)
                name2_chars.remove(char)

                return "".join(name1_chars), "".join(name2_chars)
            
    def compute_relationship(self):
        name1_remain, name2_remain = self.compute_remaining_characters()
        count1 = len(name1_remain)
        count2 = len(name2_remain)
        total = count1 + count2

        if total == 0:
            return (
                 name1_remain,
                 name2_remain,
                 count1,
                 count2,
                 total,
                 "Not compatible"
            )
        
         flames = ["F", "L", "A", "M", "E", "S"]
        while len(flames) > 1:
            iv = (total % len(flames)) - 1
            if iv >= 0:
                flames = flames[iv + 1:] + flames[:iv]
            else:
                flames.pop()

                flames_result = {
                     "F": "Friendship",
                     "L": "Love",
                     "A": "Affection",
                     "M": "Marriage",
                     "E": "Enemy",
                     "S": "Sibling"
                }

                return (
                   name1_remain,
                   name2_remain,
                    count1,
                    count2,
                    total,
                    flames_result[flames[0]]
                 )
            
            while True:
                name1 = input("Enter first name: ")
                name2 = input("Enter second name: ")

                game = flamesGames(name1, name2)
                