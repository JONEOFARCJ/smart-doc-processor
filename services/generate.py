def generate(query, retrieved):

    if not retrieved:

        return "Information not found"

    return f"""
Question:
{query}

Answer:
{retrieved[0]}
"""


if __name__=="__main__":

    query="How many leave days do interns get?"

    retrieved=[

        "Interns receive 10 leave days per year"

    ]

    result=generate(
        query,
        retrieved
    )

    print(result)