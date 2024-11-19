import sqlite3
import numpy as np

# Connect to the SQLite database (or create it if it doesn't exist)
def connect_database():
    conn = sqlite3.connect('data/criminal_eye_db.db')  # Database name
    return conn

# Create the database table if it doesn't already exist
def create_table():
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS eye_data (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        criminal_id INTEGER NOT NULL,
                        feature_vector BLOB NOT NULL,
                        image_path TEXT NOT NULL)''')
    conn.commit()
    conn.close()

# Insert eye data into the database
def insert_eye_data(criminal_id, feature_vector, image_path):
    conn = connect_database()
    cursor = conn.cursor()

    # Convert feature vector (numpy array) to bytes
    feature_vector_bytes = feature_vector.tobytes()

    cursor.execute("INSERT INTO eye_data (criminal_id, feature_vector, image_path) VALUES (?, ?, ?)", (criminal_id, feature_vector_bytes, image_path))
    conn.commit()
    conn.close()

# Retrieve eye data by criminal ID
def get_eye_data_by_criminal_id(criminal_id):
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM eye_data WHERE criminal_id = ?", (criminal_id,))
    result = cursor.fetchall()

    conn.close()

    # Process the result to convert the feature vector back into a numpy array
    if result:
        records = []
        for record in result:
            # Extract feature vector (BLOB) and convert back to numpy array
            feature_vector = np.frombuffer(
                record[2], dtype=np.float32)  # Adjust dtype as needed
            image_path = record[3]
            records.append((record[0], record[1], feature_vector, image_path))
        return records
    else:
        return None

# Update eye data for a specific criminal_id
def update_eye_data(criminal_id, new_feature_vector, new_image_path):
    conn = connect_database()
    cursor = conn.cursor()

    # Convert new feature vector to bytes
    new_feature_vector_bytes = new_feature_vector.tobytes()

    cursor.execute("UPDATE eye_data SET feature_vector = ?, image_path = ? WHERE criminal_id = ?", (new_feature_vector_bytes, new_image_path, criminal_id))
    conn.commit()
    conn.close()

# Delete eye data by criminal ID
def delete_eye_data(criminal_id):
    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM eye_data WHERE criminal_id = ?", (criminal_id,))
    conn.commit()
    conn.close()


# Example Usage
if __name__ == "__main__":
    create_table()

    # Example: Insert some eye data
    criminal_id = 1
    # Example: Random feature vector (Replace with actual data)
    feature_vector = np.random.rand(128)
    image_path = 'path_to_eye_image.jpg'

    insert_eye_data(criminal_id, feature_vector, image_path)

    # Example: Retrieve data for criminal ID 1
    eye_data = get_eye_data_by_criminal_id(1)
    if eye_data:
        print("Eye Data Found:")
        for record in eye_data:
            print(
                f"ID: {record[0]}, Criminal ID: {record[1]}, Image Path: {record[3]}")
            # Display first 10 elements of the feature vector
            print(f"Feature Vector: {record[2][:10]}...")
    else:
        print("No eye data found for the given criminal ID.")

    # Example: Update eye data
    new_feature_vector = np.random.rand(128)  # Example: New feature vector
    new_image_path = 'new_path_to_eye_image.jpg'
    update_eye_data(criminal_id, new_feature_vector, new_image_path)

    # Example: Delete eye data
    delete_eye_data(criminal_id)
