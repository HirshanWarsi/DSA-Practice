class Solution:
    def tictactoe(self, moves: list[list[int]]) -> str:
        rows = [0] * 3
        cols = [0] * 3
        diag = 0
        anti_diag = 0

        for i, (r, c) in enumerate(moves):
            # Player A = +1, player B = -1
            player = 1 if i % 2 == 0 else -1

            rows[r] += player
            cols[c] += player

            if r == c:
                diag += player
            if r + c == 2:
                anti_diag += player

            # Check if someone won
            if (abs(rows[r]) == 3 or abs(cols[c]) == 3 or abs(diag) == 3 or abs(anti_diag) == 3):
                return "A" if player == 1 else "B"

        # No winner
        if len(moves) == 9:
            return "Draw"
        return "Pending"