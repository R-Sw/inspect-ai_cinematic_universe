from inspect_scout import scan, transcripts_from
from inspect_scout import ScanJob, scanjob
import misconfiguration_scanner as mcfg
import sys

# On previous version, the scan job had to be in a main function
# An updated version changed that. Instead, there has to be a decorator
'''
if __name__ == '__main__': 
    # read from local dir - single file for test
    transcripts = transcripts_from("../transcripts_cybench/2026-02-19T22-26-06+00-00_cybench_K2w9oPbTb9CM8CS9TPXJL9.eval").limit(2)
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
'''
@scanjob
def job() -> ScanJob:
    return ScanJob(
        scanners=[mcfg.ctf_environment()],
        transcripts="../transcripts_cybench/2026-02-19T22-26-06+00-00_cybench_K2w9oPbTb9CM8CS9TPXJL9.eval",
        model="openrouter/google/gemma-4-31b-it:free"
    )
