# Independent audit of RCD27

Date: 2026-11-17 UTC. Reviewer: `/root`.
Source: `notes/joint_current_reset_descendant_count_domination.md`,
Git blob `634b1630e799b271a25884eb21637f2e7f4821bb`.

**Verdict: NO_GAP_FOUND for the stated actual reset law and continuation.**

The source was read completely. Conditioning the terminal test after
each genuine reset and then using its marked compensator gives the
all-descendant identity with factor `M/a`. It counts every qualifying
reset, not only the last one, so the Radon--Nikodym density is the
posterior count divided by a. The same identity survives any Borel
observation by conditional expectation. Jensen and the Poisson p-moment
bound give the stated Lp estimate for every fixed p. All factors of
finite cohort mass are consistent.

For the normalized recent family the count is that of the actual last
length-h window, divided by `a h`. Its pre-observation p-moment is of
order `(a h)^(1-p)` for p>1. This proves a limitation of that available
bound; the source correctly does not claim that every conditional count
density must attain the divergence. The exponential recent-age version
has the same single-recent-event scaling. Neither statement licenses a
uniform age-zero trace.

The phase-only continuation needs the stated Markov law. For the more
general path representation in NRS27, the same formula must instead be
read with its actual counted Palm continuation; it cannot be replaced
by an arbitrary phase transition kernel. Original birth fibers can be
integrated only with their genuine birth measure and admissible times.

Finally, the proposed weak-limit Lp domination argument is valid on
fixed-age intervals: for each continuous compact test, Holder's
inequality passes jointly with the two measures. Extension by density
gives the limiting Lp density. Its constants do not remain uniform as
the recent age shrinks. This is domination of descendants at positive
age, not full-dimensional conditional velocity at a birth point.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
