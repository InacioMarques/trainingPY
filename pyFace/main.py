import tkinter as tk
from src.physics.eyes import eyesPhysics
from src.tools.obj import objXandY 

class App(tk.Tk):
    def __init__(self):#init tkinter
        super().__init__()
        self.geometry("500x500")
        self.title("happy face")

        #start to init the canvas
        self.canvas = tk.Canvas(self, bg= "blue", height=500, width=500)
        self.face = self.canvas.create_oval(50, 50, 450, 450, 
                                            fill="yellow"
        )
        self.leftEye = self.canvas.create_oval(100, 100, 200, 200, 
                                            fill="white"
        )
        self.rightEye = self.canvas.create_oval(300, 100, 400, 200, 
                                            fill="white"
        )
        self.leftIris = self.leftEye = self.canvas.create_oval(138.5, 138.5, 162.5, 162.5, 
                                            fill="black"
        )
        self.rightIris = self.canvas.create_oval(338.5, 138.5, 362.5, 162.5, 
                                            fill="black"
        )

        #set up the eyesPhysics
        self.eyePhysic = eyesPhysics(self.leftIris, self.rightIris, objXandY(x=150, y=150), objXandY(x=350, y=150), 25, 100, 500, 500)

        #attach the cursor movement to the eye physic
        self.canvas.bind("<Motion>", lambda e: self.eyePhysic.moveEyes(event = e, canvas = self.canvas))

        self.canvas.pack()

#start the app
app = App()
app.mainloop()