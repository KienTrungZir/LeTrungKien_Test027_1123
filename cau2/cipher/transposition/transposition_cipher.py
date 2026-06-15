import math

class TranspositionCipher:
    def __init__(self):
        pass

    def encrypt(self, text, key):
        encrypted_text = ''
        for col in range(key):
            pointer = col
            while pointer < len(text):
                encrypted_text += text[pointer]
                pointer += key
        return encrypted_text

    def decrypt(self, text, key):
        import math
        numOfColumns = int(math.ceil(len(text) / float(key)))
        numOfRows = key
        numOfShadedBoxes = (numOfColumns * numOfRows) - len(text)
        decrypted_text = [''] * numOfColumns
        row, col = 0, 0
        
        for symbol in text:
            decrypted_text[col] += symbol
            col += 1
            
            if (col == numOfColumns) or (col == numOfColumns - 1 and row >= numOfRows - numOfShadedBoxes):
                col = 0
                row += 1
                
        return ''.join(decrypted_text)
