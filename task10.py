
def stream_raw_images(image_records):
    for record in image_records:
        yield record


def augment_stream(generator_source):
    for record in generator_source:
        if not record["pixels"]:
            continue

        record["augmented"] = True
        yield record


def normalize_stream(generator_source):
    for record in generator_source:
        record["pixels"] = [
            pixel / 255.0
            for pixel in record["pixels"]
        ]
        yield record


raw_batch = [
    {"image_id": 1, "pixels": [0, 128, 255]},
    {"image_id": 2, "pixels": []},
    {"image_id": 3, "pixels": [64, 192, 32]}
]

pipeline = normalize_stream(
    augment_stream(
        stream_raw_images(raw_batch)
    )
)

for processed_record in pipeline:
    print(processed_record)
