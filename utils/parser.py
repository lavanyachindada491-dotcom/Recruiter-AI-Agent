def parse_ai_response(response):

    data = {}

    lines = response.split("\n")

    for line in lines:

        if ":" in line:

            key, value = line.split(":", 1)

            data[key.strip()] = value.strip()

    return data