from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_pages(pages, chunk_size=1000, chunk_overlap=200):
    """
    Combine PDF pages into one text stream and split it into chunks.

    Each chunk retains the page numbers of the PDF pages
    that it overlaps with.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    combined_text = ""
    page_ranges = []

    current_position = 0

    for page in pages:
        text = page["text"]

        start_position = current_position

        combined_text += text

        current_position += len(text)

        end_position = current_position

        page_ranges.append({
            "page_number": page["page_number"],
            "start": start_position,
            "end": end_position
        })

        combined_text += "\n\n"
        current_position += 2

    raw_chunks = splitter.split_text(combined_text)

    chunks = []

    search_position = 0

    for index, chunk in enumerate(raw_chunks, start=1):

        start_position = combined_text.find(
            chunk,
            search_position
        )

        if start_position == -1:
            raise ValueError(
                "Could not locate chunk in combined text."
            )

        end_position = start_position + len(chunk)

        page_numbers = []

        for page in page_ranges:
            overlaps = (
                start_position < page["end"]
                and end_position > page["start"]
            )

            if overlaps:
                page_numbers.append(
                    page["page_number"]
                )

        chunks.append({
            "chunk_id": f"chunk_{index:04d}",
            "text": chunk,
            "page_numbers": page_numbers
        })

        search_position = max(
            start_position + 1,
            end_position - chunk_overlap
        )

    return chunks
