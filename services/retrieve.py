def retrieve(query, chunks):

    results = []

    for chunk in chunks:

        if query.lower() in chunk.lower():

            results.append(chunk)

    return results


if __name__=="__main__":

    chunks = [

        "Interns receive 10 leave days",

        "Office timing is 9 to 6",

        "Remote work allowed"
    ]

    query="leave"

    answer = retrieve(query, chunks)

    print(answer)