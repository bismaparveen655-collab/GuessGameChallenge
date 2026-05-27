def statue(statue):
    match statue:
        case 200:
            return "no classer"

        case 2000:
            return "buhl"

        case _:
            return "ghj"

print(statue(200))