import cv2

# Create Haar Cascade object to detect face
face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
smile_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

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

        # Slice out the face part from the frame to identify eye and smile within the face area only
        roi_gray = gray_frame[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]

        # Detect smile and eyes on the face
        smiles = smile_cascade.detectMultiScale(roi_gray, 1.7, 12)
        eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 7)

        if len(smiles) > 0:
            cv2.putText(frame, "Smile Detected", (x, y-30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        if len(eyes) > 0:
            cv2.putText(frame, "Eyes Detected", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    # Display webcam feed on screen
    cv2.imshow("Webcam Live", frame)

    # On hitting 'q', shut down the live webcam
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Shutdown all windows opened by CV2
video_capture.release()
cv2.destroyAllWindows()
