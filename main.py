import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
fullbody_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_fullbody.xml'
)

video = cv2.VideoCapture('data/peoplenyc.mp4')

ret = True

while ret:
    ret, frame = video.read()
    if ret == False:
        break

    frame = cv2.resize(frame, (640, 360))

    faces = face_cascade.detectMultiScale(frame, 1.2, 3)
    fullbody = fullbody_cascade.detectMultiScale(frame, 1.2, 3)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 4)
        face_text = cv2.putText(
            frame,
            "FACE",
            (x, y + 10),
            cv2.FONT_HERSHEY_SCRIPT_COMPLEX,
            .7,
            (0, 0, 0)
        )

    for (x, y, w, h) in fullbody:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 4)
        body_text = cv2.putText(
            frame,
            "full body",
            (x, y + 10),
            cv2.FONT_HERSHEY_SCRIPT_COMPLEX,
            .7,
            (0, 255, 0)
        )

    # Displaying the output
    cv2.imshow('vid', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()