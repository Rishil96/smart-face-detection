import cv2

# Create Haar Cascade object to detect face
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# Create Video Capture object
video_capture = cv2.VideoCapture(0)

# Run while loop to start video capture
while True:
    ret, frame = video_capture.read()
    # Break out of the loop if a frame wasn't captured
    if not ret:
        break

    # Convert frame to grayscale
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect all faces using cascade classifier
    faces = face_cascade.detectMultiScale(gray_frame, 1.1, 5)

    # Draw a rectangle on the detected faces in the frame
    for (x, y, w, h) in faces:
        cv2.rectangle(img=frame, pt1=(x, y), pt2=(x+w, y+h), color=(0, 255, 0), thickness=2)

    # Display webcam feed on screen
    cv2.imshow("Webcam Live", frame)

    # On hitting 'q', shut down the live webcam
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Shutdown all windows opened by CV2
video_capture.release()
cv2.destroyAllWindows()
