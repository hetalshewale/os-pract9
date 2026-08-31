def fifo(pages, frames):
    memory = []
    page_faults = 0
    page_hits = 0

    print("\n--- FIFO PAGE REPLACEMENT ---")

    for page in pages:
        if page in memory:
            page_hits += 1
            status = "Hit"
        else:
            page_faults += 1
            status = "Fault"

            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)

        print("Page:", page, "Frames:", memory, status)

    hit_ratio = page_hits / len(pages)
    miss_ratio = page_faults / len(pages)

    print("\nTotal Page Faults:", page_faults)
    print("Total Page Hits:", page_hits)
    print("Hit Ratio:", round(hit_ratio, 2))
    print("Miss Ratio:", round(miss_ratio, 2))


def lru(pages, frames):
    memory = []
    page_faults = 0
    page_hits = 0

    print("\n--- LRU PAGE REPLACEMENT ---")

    for page in pages:
        if page in memory:
            page_hits += 1
            status = "Hit"

#move recently used page to the end
            memory.remove(page)
            memory.append(page)

        else:
            page_faults += 1
            status = "Fault"

            if len(memory) < frames:
                memory.append(page)
            else:
#remove least recently used page
                memory.pop(0)
                memory.append(page)

        print("Page:", page, "Frames:", memory, status)

    hit_ratio = page_hits / len(pages)
    miss_ratio = page_faults / len(pages)

    print("\nTotal Page Faults:", page_faults)
    print("Total Page Hits:", page_hits)
    print("Hit Ratio:", round(hit_ratio, 2))
    print("Miss Ratio:", round(miss_ratio, 2))


#main program

pages = list(map(int, input("Enter page reference string: ").split()))
frames = int(input("Enter number of frames: "))

fifo(pages, frames)
lru(pages, frames)
