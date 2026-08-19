import numpy as np
import cv2
from sklearn.neighbors import KNeighborsClassifier
import pickle


def extract_lbp_features(eye_image):
    """
    Extract Local Binary Pattern (LBP) features from the eye image.
    This version does not require skimage but will implement a simpler LBP extraction.
    """
    # Convert the image to grayscale
    eye_image_gray = cv2.cvtColor(eye_image, cv2.COLOR_BGR2GRAY)

    # Size of the image
    height, width = eye_image_gray.shape

    # Parameters for LBP
    radius = 1
    neighbors = 8

    # Create an empty LBP image
    lbp_image = np.zeros_like(eye_image_gray)

    # Calculate LBP for each pixel (excluding border pixels)
    for y in range(radius, height - radius):
        for x in range(radius, width - radius):
            # Define the local neighborhood of the current pixel
            pixel_value = eye_image_gray[y, x]
            binary_values = []

            for dy in range(-radius, radius + 1):
                for dx in range(-radius, radius + 1):
                    if dx == 0 and dy == 0:
                        continue
                    neighbor_value = eye_image_gray[y + dy, x + dx]
                    binary_values.append(
                        1 if neighbor_value >= pixel_value else 0)

            # Convert the binary values to a decimal number and assign it to the LBP image
            lbp_code = sum([val << i for i, val in enumerate(binary_values)])
            lbp_image[y, x] = lbp_code

    # Compute the histogram of the LBP image
    lbp_hist, _ = np.histogram(
        lbp_image.ravel(), bins=np.arange(0, 256), range=(0, 255))
    lbp_hist = lbp_hist.astype('float')

    # Normalize the histogram to create a feature vector
    lbp_hist /= (lbp_hist.sum() + 1e-6)  # Avoid division by zero
    return lbp_hist


def train_knn_model(training_images, labels):
    """
    Train a KNN classifier using LBP features extracted from the training eye images.
    """
    features = []

    for img in training_images:
        features.append(extract_lbp_features(img))

    # Convert the list of features to a numpy array
    features = np.array(features)

    # Train a KNN classifier
    knn_model = KNeighborsClassifier(n_neighbors=3)
    knn_model.fit(features, labels)

    # Save the trained model to a file
    with open('knn_model.pkl', 'wb') as f:
        pickle.dump(knn_model, f)

    print("KNN model trained and saved successfully!")


def recognize_eye(eye_image):
    """
    Recognize the identity of an eye image using the pre-trained KNN model.
    """
    try:
        # Extract features from the eye image using LBP
        feature_vector = extract_lbp_features(eye_image)

        # Load the pre-trained KNN model
        # nosec B301 -- loads this project's own model artifact (produced by
        # the training step above), not data from an untrusted source.
        with open('knn_model.pkl', 'rb') as f:
            knn_model = pickle.load(f)  # nosec B301

        # Perform recognition (prediction)
        identity = knn_model.predict([feature_vector])
        return identity[0]  # Return predicted identity

    except Exception as e:
        print(f"Error during eye recognition: {e}")
        return None


# Example usage:
if __name__ == "__main__":
    # You can load a test image here (ensure to use a grayscale or BGR image)
    test_eye_image = cv2.imread('../gui/assets/test_eyes.jpg')

    # Recognize the eye (assuming it's already cropped to a region of interest)
    identity = recognize_eye(test_eye_image)

    if identity is not None:
        print(f"Predicted Identity: {identity}")
    else:
        print("Eye recognition failed.")
