def generate_domains(brand):
    domains =[]

    brand =brand.lower().replace(" ","")

    domains.append(f"{brand}.com")
    domains.append(f"{brand}-login.com")
    domains.append(f"{brand}-secure.com")
    domains.append(f"{brand}-support.com")

    if len(brand) > 3:
        domains.append(f"{brand}{brand[-1]}.com")

    return domains