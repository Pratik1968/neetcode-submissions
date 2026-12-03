class Solution {
    public boolean isValidSudoku(char[][] board) {
        Map<Integer,List<Character>> cols = new HashMap<>();
        Map<Integer,List<Character>> rows = new HashMap<>();
        Map<List<Integer>,List<Character>> squares = new HashMap<>();

        for(int y = 0;y<board.length;y++){
            for(int x=0;x<board[0].length;x++){
                if (board[x][y] =='.') continue;
                if (
                cols.getOrDefault(x,List.of()).contains(board[x][y])
                ||
                rows.getOrDefault(y,List.of()).contains(board[x][y])
                ||
            squares.getOrDefault(List.of(x/3,y/3),List.of()).contains(board[x][y])){
                    return false;
                    }
           cols.computeIfAbsent(x, k -> new ArrayList<>()).add(board[x][y]);

            rows.computeIfAbsent(y, k -> new ArrayList<>()).add(board[x][y]);

            squares.computeIfAbsent(List.of(x/3,y/3), k -> new ArrayList<>()).add(board[x][y]);

            }
        }
       return true;

    }
}
