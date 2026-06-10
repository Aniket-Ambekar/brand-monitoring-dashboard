import dns.resolver

def check_domain(domain):
    try:
        answers = dns.resolver.resolve(domain, "A")

        ips = []

        for answer in answers:
            ips.append(answer.to_text())

        return "Active", ips

    except:
        return "Inactive", []