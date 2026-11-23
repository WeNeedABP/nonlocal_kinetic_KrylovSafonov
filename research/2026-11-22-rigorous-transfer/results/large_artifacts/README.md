# Exact reconstruction of the largest numerical artifacts

The GitHub connector rejects request bodies larger than 16 MiB. The three
large files listed in [manifest.json](manifest.json) are therefore preserved
as raw byte parts, each at most 8 MiB. This is a transport representation;
it does not round, quantize, recompute or change any array or native file.
All smaller NPZ and PNG artifacts retain their native paths.

From the repository root, verify the parts and reconstruct any missing
native files with:

```sh
python research/2026-11-22-rigorous-transfer/scripts/large_artifact_parts.py --reconstruct
```

The script verifies every part's offset, byte count, SHA-256 and Git blob
identity, concatenates it in the recorded order, and checks both whole-file
hashes. It refuses to overwrite a differing existing native file. Without
`--reconstruct` it performs verification only. All three artifacts were
reconstructed in memory and compared byte-for-byte with their native local
files during this research window. The existing numerical manifests retain
the original native paths and hashes.

The files represented are the 14,195,997-byte random-seed one-dimensional
optimization, the 78,802,522-byte refined full-dimensional NPZ, and its
76,209,823-byte independently verified byte-shuffled ZIP. The last is also
preserved even though it is a lossless alternative encoding of the NPZ.
Its separate decoder and exact Python/zlib verification remain in the
full-dimensional result record.
