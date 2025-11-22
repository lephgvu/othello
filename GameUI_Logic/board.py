import turtle # Thư viện đồ họa con rùa


SQUARE = 50   # Kích thước 1 ô vuông (50px)
TILE = 20     # Bán kính quân cờ (nhỏ hơn ô vuông để nằm gọn bên trong)
BOARD_COLOR = 'forest green' # Màu nền bàn cờ
LINE_COLOR = 'black'         # Màu đường kẻ
TILE_COLORS = ['black', 'white'] # Danh sách màu quân cờ (0: Đen, 1: Trắng)

class Board:
    ''' Board class.
        Attributes: n, an integer for number of squares for a row/column
                    board, a nested list which stores the state of the board
                    (0 for no tile, 1 for black tiles and 2 for white tiles)
                    square_size, an integer for size of the squares
                    board_color, a string for color of the board
                    line_color, a string for color of the lines of the board
                    tile_size, an integer for size of the radius of the tile
                    tile_colors, a list of strings for colors of the tile
                    move, a tuple for coordinates of the player's next move
        n (integer) is required in the __init__ function
        board (list), square_size (integer), board_color (string), 
        line_color (string), tile_size (integer), tile_colors (list), 
        move (tuple) are not taken in the __init__

        Methods: draw_board, draw_lines, is_on_board, is_on_line, 
                 convert_coord, get_coord, get_tile_start_pos, draw_tile, 
                 __str__ and __eq__
    '''

    def __init__(self):
        self.n = 8  
        # Kích thước bàn cờ 8 x 8
        # Tạo ma trận 2 chiều 8 x 8 chứa toàn số 0 (0: ô trống, 1: đen, 2: trắng)
        self.board = [[0] * 8 for i in range(8)] 
        self.move = () # Lưu tọa độ nước đi hiện tại (row, col)


        self.square_size = 50
        self.board_color = 'forest green'
        self.line_color = 'black'
        self.tile_size = 20
        self.tile_colors = ['black', 'white']

    def draw_board(self):
        turtle.setup(self.n * self.square_size + self.square_size, self.n * self.square_size + self.square_size)
        turtle.screensize(self.n * self.square_size, self.n * self.square_size)
        turtle.bgcolor('white')

        othello = turtle.Turtle(visible = False)
        othello.penup()
        othello.speed(0)
        othello.hideturtle()

        othello.color(self.line_color, self.board_color)
        
        corner = -self.n * self.square_size / 2
        othello.setposition(corner, corner)
        
        othello.begin_fill()
        for i in range(4):
            othello.pendown()
            othello.forward(self.square_size * self.n)
            othello.left(90)
        othello.end_fill()
        
        for i in range(self.n + 1):
            othello.setposition(corner, self.square_size * i + corner)
            self.draw_lines(othello)
        
        othello.left(90)
        for i in range(self.n + 1):
            othello.setposition(self.square_size * i + corner, corner)
            self.draw_lines(othello)

    def draw_lines(self, turt):
        turt.pendown()
        turt.forward(self.square_size * self.n)
        turt.penup()

    # Tính toán vị trí tâm để vẽ hình tròn dựa dựa trên toạ độ hàng, cột
    def get_tile_start_pos(self, square):
        ''' Method: get_tile_start_pos
            Parameters: self, square (tuple of integers)
            Returns: a tuple containing the (x, y) coordinates of the starting 
                     position for drawing the tile and the radius of the tile
            
            Does: Calculates the (x, y) coordinates of the starting position
                  for drawing the tile, and sets the radius of the tile to
                  draw.
                  
                  About the input: square is the (row, col) of a square
        '''
        if square == ():
            return ()
        
        for i in range(2):
            if square[i] not in range(self.n):
                return ()

        row, col = square[0], square[1]

        y = ((self.n - 1) / 2 - row) * self.square_size
        if col < self.n / 2:
            x = (col - (self.n - 1) / 2) * self.square_size - self.tile_size
            r = - self.tile_size
        else:
            x = (col - (self.n - 1) / 2) * self.square_size + self.tile_size
            r = self.tile_size
        
        return ((x, y), r)

    # Vẽ quân cờ lên bàn cờ tại vị trí đã tính toán
    def draw_tile(self, square, color):
        ''' Method: draw_tile
            Parameters: self, square (tuple of integers), color (integer)
            Returns: nothing
            Does: Draws a tile of a specific color on the board 
                  using turtle graphics.
                
                  About the input: square is the (row, col) of the square in 
                  which the tile is drawn; color is an integer 0 or 1 to 
                  represent the 1st or 2nd color in the list of colors 
                  (self.colors) to use.
        '''
        # Get starting position and radius of the tile
        pos = self.get_tile_start_pos(square)
        if pos:
            coord = pos[0]
            r = pos[1]
        else:
            print('Error drawing the tile...')
            return
        
        # Create the turtle to draw the tile
        tile = turtle.Turtle(visible = False)
        tile.penup()
        tile.speed(0)
        tile.hideturtle()

        # Set color of the tile
        tile.color(self.tile_colors[color])

        # Move the turtle to the starting postion for drawing
        tile.setposition(coord)
        tile.setheading(90)
        
        # Draw the tile
        tile.begin_fill()
        tile.pendown()
        tile.circle(r)
        tile.end_fill()

    def __str__(self):
        ''' 
            Returns a printable version of the board to print.
        '''
        explanation = 'State of the board:\n'
        board_str = ''
        for row in self.board:
            board_str += str(row) + '\n' 
        printable_str = explanation + board_str

        return printable_str

    def __eq__(self, other):
        '''
            Compares two instances. 
            Returns True if they have the same board attribute, 
            False otherwise.
        '''
        return self.board == other.board
