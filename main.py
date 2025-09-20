import cv2

# Create Video Capture object
video_capture = cv2.VideoCapture(0)

# Run while loop to start video capture
while True:
    ret, frame = video_capture.read()
    # Break out of the loop if a frame wasn't captured
    if not ret:
        break
    # Display webcam feed on screen
    cv2.imshow("Webcam Live", frame)
    # On hitting 'q', shut down the live webcam
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Shutdown all windows opened by CV2
video_capture.release()
cv2.destroyAllWindows()
