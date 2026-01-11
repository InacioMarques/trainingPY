class objXandY():#obj class for x and y position
    def __init__(self, x, y):
        self.x = x
        self.y = y

class objComparison():#function to check which side of each eye the cursor is on
    def __init__(self, event, anotherSelf):
        self.leftEyesTop = event.y < anotherSelf.leftEyeCenter.y
        self.leftEyesBottom = event.y > anotherSelf.leftEyeCenter.y
        self.leftEyesLeft = event.x < anotherSelf.leftEyeCenter.x
        self.leftEyesRight = event.x > anotherSelf.leftEyeCenter.x
        self.rightEyesTop = event.y < anotherSelf.rightEyeCenter.y
        self.rightEyesBottom = event.y > anotherSelf.rightEyeCenter.y
        self.rightEyesLeft = event.x < anotherSelf.rightEyeCenter.x
        self.rightEyesRight = event.x > anotherSelf.rightEyeCenter.x

class eyesCords():#new eyes cords obj
    def __init__(self, leftEyeX, leftEyeY, rightEyeX, rightEyeY):
        self.leftEyeX = leftEyeX
        self.leftEyeY = leftEyeY
        self.rightEyeX = rightEyeX
        self.rightEyeY = rightEyeY
        