from ultralytics import YOLO
model=YOLO("best.pt")
result=model.predict("C:/Users/SHREYA/OneDrive/Desktop/INTERNSHIPYOLO/00043_GMC Savana Van 2012.jpg")
result[0].show()

