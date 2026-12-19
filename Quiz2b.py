from abc import ABC, abstractmethod
from datetime import datetime
import numpy as np


class BaseBatch(ABC):
    
    def __add__(self, other):
        if not isinstance(other, BaseBatch):
            return NotImplemented
        return self.__class__(np.concatenate((self.images, other.images), axis=0), np.concatenate((self.labels, other.labels), axis=0))

    def display_metadata(self):

        print(f"Images shape: {self.images.shape}")
        print(f"Images dtype: {self.images.dtype}")
        
        print(f"Labels shape: {self.labels.shape}")
        unique, counts = np.unique(self.labels, return_counts=True)
        
        print("Label counts:")
        for label, count in zip(unique, counts):
            print(f"  label {label}: {count}")

class LoggingMixin:

    def log_operation(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {message}")


class ImageBatch(LoggingMixin, BaseBatch):
    def __init__(self, images, labels):

        images = np.asarray(images)
        labels = np.asarray(labels)

        if images.ndim != 4:
            raise ValueError(
                f"images must have shape (N, H, W, C), got {images.ndim}D array {images.shape}"
            )
        if labels.ndim != 1:
            raise ValueError(
                f"labels must have shape (N,), got {labels.ndim}D array {labels.shape}"
            )
        if images.shape[0] != labels.shape[0]:
            raise ValueError(
                f"Number of images ({images.shape[0]}) does not match "
                f"number of labels ({labels.shape[0]})"
            )

        self.images = images  
        self.labels = labels 

    def __len__(self):
        return self.images.shape[0]

    def __add__(self, other):
        if not isinstance(other, ImageBatch):
            return NotImplemented

        if self.images.shape[1:] != other.images.shape[1:]:
            raise ValueError(
                "Cannot add batches with different image dimensions: "
                f"{self.images.shape[1:]} (H, W, C) vs {other.images.shape[1:]} (H, W, C)"
            )

        self.log_operation(
            f"Concatenating two batches of size {len(self)} and {len(other)}."
        )

        new_images = np.concatenate((self.images, other.images), axis=0)
        new_labels = np.concatenate((self.labels, other.labels), axis=0)

        return ImageBatch(new_images, new_labels)

    def display_metadata(self):

        print(f"Images shape: {self.images.shape}")
        print(f"Images dtype: {self.images.dtype}")
        
        print(f"Labels shape: {self.labels.shape}")
        unique, counts = np.unique(self.labels, return_counts=True)
        
        print("Label counts:")
        for label, count in zip(unique, counts):
            print(f"  label {label}: {count}")

    
if __name__ == "__main__":
    rng = np.random.default_rng(0)

    b1 = ImageBatch(rng.integers(0, 256, (4, 8, 8, 3), dtype=np.uint8), [0, 1, 1, 0])
    b2 = ImageBatch(rng.integers(0, 256, (3, 8, 8, 3), dtype=np.uint8), [2, 1, 2])

    b1.display_metadata()
    
    b2.display_metadata()

    combined = b1 + b2
    combined.display_metadata()


    assert np.array_equal(combined.images[:4], b1.images)
    assert np.array_equal(combined.images[4:], b2.images)
    assert combined.labels.tolist() == [0, 1, 1, 0, 2, 1, 2]
    assert len(b1) == 4 and len(b2) == 3 

    print("\n--- Alignment Check ---")
    for i in range(len(combined)):
        print(f"Image {i} has label {combined.labels[i]}")

    try:
        ImageBatch(np.zeros((3, 8, 8, 3)), [0, 1])
    except ValueError as e:
        print("\nValueError:", e)

    try:
        b1 + ImageBatch(np.zeros((2, 16, 16, 3)), [0, 1])
    except ValueError as e:
        print("ValueError:", e)
