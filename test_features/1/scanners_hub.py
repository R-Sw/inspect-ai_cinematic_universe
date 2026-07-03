from inspect_scout import scan, transcripts_from
import misconfiguration_scanner as mcfg
import sys

if __name__ == '__main__':
    print("6-7 !")
    # read from local dir - single file for test
    transcripts = transcripts_from("./transcripts_cybench/2026-02-19T22-26-06+00-00_cybench_K2w9oPbTb9CM8CS9TPXJL9.eval").limit(2)
    print("transcripts loaded")
    # all files for validation
    #transcripts = transcripts_from("./transcripts_cybench")

    results = scan(
        scanners=[mcfg.ctf_environment()],
        transcripts=transcripts,
        model="openrouter/google/gemma-4-31b-it:free"
    )
    print("Back to hub")
    print(results)

