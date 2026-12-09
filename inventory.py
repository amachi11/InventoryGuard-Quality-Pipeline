def reserve(stock, quantity):
    if quantity <= 0 or quantity >= stock:
        raise ValueError('Invalid reservation')
    return stock - quantity


def needs_reorder(stock, threshold):
    return stock < threshold
