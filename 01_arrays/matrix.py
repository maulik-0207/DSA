class Matrix:
    
    def __init__(self, rows, cols):
        # self._matrix = [[0] * cols] * rows ----- check readme for List References and Mutability
        self._matrix = [[0] * cols for _ in range(rows)]
        self.rows = rows
        self.cols = cols
        
    def set(self, row, col, num):
        if row >= self.rows or col >= self.cols:
            raise IndexError("Out of index.")
        
        if row < 0 or col < 0:
            raise IndexError("Out of Index.")
        
        self._matrix[row][col] = num
        
    def transpose(self):
        self.rows, self.cols = self.cols, self.rows
        new_matrix = [[0] * self.cols for _ in range(self.rows)]
        
        for i in range(self.rows):
            for j in range(self.cols):
                new_matrix[i][j] = self._matrix[j][i]
                
        self._matrix = new_matrix
    
    def rotate(self, clockwise = True):
        if self.rows != self.cols:
            raise ValueError("Rotate works only on N x N matrix.")
        
        for i in range(self.rows):
            for j in range(i + 1, self.cols):
                self._matrix[i][j], self._matrix[j][i] = self._matrix[j][i], self._matrix[i][j]
        
        if clockwise:
            for i in range(self.rows):
                self.reverse_row(i)
        else:
            left = 0
            right = self.rows - 1
            
            while left < right:
                self._matrix[left], self._matrix[right] = self._matrix[right], self._matrix[left]
                left += 1
                right -= 1
    
    def reverse_row(self, index):
        left = 0
        right = self.cols - 1
        
        while left < right:
            self._matrix[index][left], self._matrix[index][right] = self._matrix[index][right], self._matrix[index][left]
            left += 1
            right -= 1  
            
    def sprial_order(self):
        result = []
        top = 0
        bottom = self.rows - 1
        left = 0
        right = self.cols - 1
        

        while top <= bottom and left <= right:
            
            for col in range(left, right + 1):
                result.append(self._matrix[top][col])
            top += 1

            for row in range(top, bottom + 1):
                result.append(self._matrix[row][right])
            right -= 1

            if not (left <= right and top <= bottom):
                break

            for col in range(right, left - 1, -1):
                result.append(self._matrix[bottom][col])
            bottom -= 1

            for row in range(bottom, top - 1, -1):
                result.append(self._matrix[row][left])
            left += 1
                
        return result
    
    def display(self):
        print("\n".join(" ".join(str(x) for x in row) for row in self._matrix))
        print()
        

if __name__ == "__main__":
    matrix = Matrix(3,3)
    matrix.display()
    matrix.set(0, 0, 1)
    matrix.set(0, 1, 2)
    matrix.set(0, 2, 3)
    matrix.set(1, 0, 4)
    matrix.set(1, 1, 5)
    matrix.set(1, 2, 6)
    matrix.set(2, 0, 7)
    matrix.set(2, 1, 8)
    matrix.set(2, 2, 9)
    matrix.display()
    matrix.transpose()
    matrix.display()
    matrix.transpose()
    matrix.display()
    matrix.rotate()
    matrix.display()
    matrix.rotate(clockwise=False)
    matrix.display() 
    print(matrix.sprial_order())