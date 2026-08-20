import os
import cv2

# OpenCV Built-in QR Code Detector
detector = cv2.QRCodeDetector()

# Image nu naam exact test.jpg kari didhu chhe
image_name = "test.jpg"

# Image path check karna
if not os.path.exists(image_name):
    print(f"\n[ERROR]: '{image_name}' file D:\\scc\\ folder ma nathi mili!\n")
else:
    # Photo read karna
    img = cv2.imread(image_name)

    # QR Code decode karna
    data, bbox, _ = detector.detectAndDecode(img)

    if data:
        print("\n====================================")
        print(f"SUCCESS! Scanned Result: {data}")
        print("====================================\n")

        # QR Code par Green Box banavvu
        n_lines = len(bbox[0])
        for i in range(n_lines):
            point1 = tuple(map(int, bbox[0][i]))
            point2 = tuple(map(int, bbox[0][(i + 1) % n_lines]))
            cv2.line(img, point1, point2, color=(0, 255, 0), thickness=3)

        # Scanned photo screen par batavvi
        cv2.imshow("Uploaded QR Code Result", img)
        print("Image Window close karva mate koi pan key dabavo...")
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("\n[RESULT]: Photo ma koi QR Code read nahi thayo.")