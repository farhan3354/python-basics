
def init_model(model_type, learning_rate=0.01, epochs=100, **options):
    return {
        "model_type": model_type,
        "learning_rate": learning_rate,
        "epochs": epochs,
        "options": options
    }


def audit_wrapper(func, *args, **kwargs):
    args = list(args)
    kwargs = kwargs.copy()

    if len(args) >= 2:
        learning_rate = args[1]
        positional_rate = True
    else:
        learning_rate = kwargs.get("learning_rate", 0.01)
        positional_rate = False

    if not (0.0 < learning_rate <= 1.0):
        print("Warning: Invalid learning rate. Resetting to 0.01.")

        if positional_rate:
            args[1] = 0.01
        else:
            kwargs["learning_rate"] = 0.01

    kwargs["audit_logged"] = True

    return func(*args, **kwargs)


result = audit_wrapper(
    init_model,
    "GradientBoost",
    learning_rate=3.5,
    epochs=250,
    subsample=0.8
)

print(result)
