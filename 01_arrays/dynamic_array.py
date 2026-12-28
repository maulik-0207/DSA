class Array:
    
    def __init__(self, size):
        self._array = [0] * size
        self.size = size
        self._current = -1
    
    def _resize(self):
        self.size = max(1, self.size * 2)
        # print(f"Resized to {self.size}")
        new_array = [0] * self.size
        for index in range(self._current + 1):
            new_array[index] = self._array[index]
        
        self._array = new_array
    
    def append(self, num):
        if self.size <= self._current + 1:
            self._resize()
        
        self._current += 1
        self._array[self._current] = num
    
    def get(self, index):
        if index < 0 or index > self._current:
            raise IndexError("Out of Index")
        return self._array[index]
    
    def set(self, index, num):
        if index < 0 or index > self._current:
            raise IndexError("Out of Index")
        self._array[index] = num
        
    
if __name__ == '__main__':
    array = Array(0)
    array.append(10)
    print(array.get(0))
    array.append(20)
    print(array.get(1))
    array.append(30)
    print(array.get(2))
    array.append(40)
    print(array.get(3))
    array.append(50)
    print(array.get(4))
