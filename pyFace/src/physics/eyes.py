from src.tools.obj import objComparison, eyesCords
from src.tools.math import math


class eyesPhysics(): # class of eye physics
    # initialization of eye physics
    def __init__(self, leftEye, rightEye, leftEyeCenter, rightEyeCenter, irisSize, mainEyesSize, sceneHeight, sceneWidth):
        # general eyes info
        self.leftEye = leftEye
        self.leftEyeCenter = leftEyeCenter
        self.rightEye = rightEye
        self.rightEyeCenter = rightEyeCenter
        self.spaceLeftInEyes = (mainEyesSize - irisSize) / 2

        #calculate margins between the center of the eyes and border of the window
        #left eye
        self.spaceOnTopLEye = leftEyeCenter.y
        self.spaceOnLeftLEye = leftEyeCenter.x
        self.spaceOnBottomLEye = sceneHeight - leftEyeCenter.y
        self.spaceOnRightLEye = sceneWidth - leftEyeCenter.x

        #rigth eye
        self.spaceOnTopREye = rightEyeCenter.y
        self.spaceOnLeftREye = rightEyeCenter.x
        self.spaceOnBottomREye = sceneHeight - rightEyeCenter.y
        self.spaceOnRightREye = sceneWidth - rightEyeCenter.x

    def moveEyes(self, event, canvas): #function to move the eyes according to the location of the cursor
        
        comparison = objComparison(event, self) #checks which side of each eye the cursor is on
        active = [name for name, value in vars(comparison).items() if value is True]#checkes witch atribute is true in the class
        
        newEyesPositon = eyesCords(
            self.leftEyeCenter.x,self.leftEyeCenter.y,
            self.rightEyeCenter.x,self.rightEyeCenter.y
        )#initialization new cords for the eyes
        
        for item in active:#calculate new position for the eyes
            match item:
                case 'leftEyesTop':
                    percentage = 1 - math.definePercentage(part = event.y, total= self.spaceOnTopLEye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.leftEyeCenter.y - newPosition
                    newEyesPositon.leftEyeY = newSpace

                case 'leftEyesLeft':
                    percentage = 1 - math.definePercentage(part = event.x, total= self.spaceOnLeftLEye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.leftEyeCenter.x - newPosition
                    newEyesPositon.leftEyeX = newSpace

                case 'leftEyesRight':
                    percentage = math.definePercentage(part = event.x - self.spaceOnLeftLEye, total= self.spaceOnRightLEye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.leftEyeCenter.x + newPosition
                    newEyesPositon.leftEyeX = newSpace
                
                case 'leftEyesBottom':
                    percentage = math.definePercentage(part = event.y - self.spaceOnTopLEye, total= self.spaceOnBottomLEye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.leftEyeCenter.y + newPosition
                    newEyesPositon.leftEyeY = newSpace

                case 'rightEyesTop':
                    percentage = 1 - math.definePercentage(part = event.y, total= self.spaceOnTopREye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.rightEyeCenter.y - newPosition
                    newEyesPositon.rightEyeY = newSpace

                case 'rightEyesLeft':
                    percentage = 1 - math.definePercentage(part = event.x, total= self.spaceOnLeftREye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.rightEyeCenter.x - newPosition
                    newEyesPositon.rightEyeX = newSpace

                case 'rightEyesRight':
                    percentage = math.definePercentage(part = event.x - self.spaceOnLeftREye, total= self.spaceOnRightREye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.rightEyeCenter.x + newPosition
                    newEyesPositon.rightEyeX = newSpace

                case 'rightEyesBottom':
                    percentage = math.definePercentage(part = event.y - self.spaceOnTopREye, total= self.spaceOnBottomREye)
                    newPosition = self.spaceLeftInEyes * percentage
                    newSpace = self.rightEyeCenter.y + newPosition
                    newEyesPositon.rightEyeY = newSpace
        else:#set new position
            canvas.coords(self.leftEye,
                newEyesPositon.leftEyeX - 12.5,
                newEyesPositon.leftEyeY - 12.5,
                newEyesPositon.leftEyeX + 12.5,
                newEyesPositon.leftEyeY + 12.5
            )

            canvas.coords(self.rightEye,
                newEyesPositon.rightEyeX - 12.5,
                newEyesPositon.rightEyeY - 12.5,
                newEyesPositon.rightEyeX + 12.5,
                newEyesPositon.rightEyeY + 12.5
            )