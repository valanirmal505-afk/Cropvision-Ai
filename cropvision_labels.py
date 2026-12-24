
from collections import defaultdict


def parse_label(label):
    """
    Convert a model label into crop and disease names.

    Example:
        wheat::Yellow (stripe) rust
    Returns:
        ("wheat", "Yellow (stripe) rust")
    """

    if not isinstance(label, str) or "::" not in label:
        return None, str(label)

    crop, disease = label.split("::", 1)

    return crop.strip(), disease.strip()


def organize_labels(labels):
    """
    Group all model labels by crop.
    """

    crop_diseases = defaultdict(list)

    for index, label in enumerate(labels):
        crop, disease = parse_label(label)

        if crop:
            crop_diseases[crop].append({
                "index": index,
                "crop": crop,
                "disease": disease,
                "full_label": label
            })

    return dict(crop_diseases)


def get_crop_list(labels):
    """
    Return the list of crops supported by the model.
    """

    return sorted(organize_labels(labels).keys())


def get_diseases_for_crop(labels, crop_name):
    """
    Return all disease classes for a selected crop.
    """

    crop_name = crop_name.strip().lower()

    grouped = organize_labels(labels)

    for crop, diseases in grouped.items():
        if crop.lower() == crop_name:
            return diseases

    return []


def get_label_by_index(labels, index):
    """
    Get the original label for a prediction index.
    """

    if index < 0 or index >= len(labels):
        return None

    return labels[index]


def get_prediction_details(labels, predicted_index):
    """
    Convert a model prediction index into readable details.
    """

    label = get_label_by_index(labels, predicted_index)

    if label is None:
        return None

    crop, disease = parse_label(label)

    return {
        "index": predicted_index,
        "crop": crop,
        "disease": disease,
        "full_label": label
    }
