# Independent audit of the bounded Fourier-measure row extension

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Verdict: **CHECKED / NO_GAP_FOUND in the stated representation class.**

## Binding and independence

Reviewed in full:
`../notes/alternate_bounded_fourier_measure_rows_have_spatial_power_nonconcentration.md`,
FMR v1, blob `68d9efd70150f679283e132eb511add385a67936`.

The reviewer did not derive the continuous-frequency routing extension
or its explicit kernel formulation. The authors disclose joint work
by /root and /root/independent_route. The reviewer previously freshly
audited the inherited PTF and MTS arguments:

- PTF `8e9a5b77ad8741b2d02ae86656658b522e001d1e`, audit
  `53e38373c17519504ac14f8a53cbae962a261c12`.
- MTS `829a206ea3694248868a90b38d7df827371eae99`, audit
  `1437fad6ad13a5a79856cc45a7700f0ec481678e`.

Those exact interfaces were checked here for the continuous library;
the present review does not claim a second independent derivation of
their entire inherited proofs.

## 1. Explicit measurable representation and actual finite-rate law

The Borel subprobability kernel Gamma and bounded Borel multiplier b
are sufficient data on the standard Borel frequency space. Integrating
the bounded character gives a Borel real row after taking its real part.
The separate evenness assumptions on Gamma and b give original mark
evenness. The subprobability mass and |b|<=1 give the claimed fixed
ellipticity interval directly. No measurable polar factorization is
required.

With finite physical support B, removing the baseline B-jumps and
replacing them by the actual bounded-rate B-kernel is an explicit
interlacing construction. A finite number of proposals only requires
evaluation at the actual left state; no state Lipschitz bound or
frequency moment is needed for this construction.

The perturbation is bounded on bounded functions by
2 epsilon_* nu_sigma(B), with the paired-generator convention used
throughout. The Kth time-ordered integral consequently has the stated
factorial bound. After inserting the Fourier kernel, absolute values
are still bounded by that same estimate because Gamma has mass at
most one and every phase character has modulus one. Fubini at each
finite order is therefore justified without discretizing the library.

## 2. Exact continuous routing and physical-time geometry

Original evenness of the joint mark/frequency kernel removes the odd
physical sine term. The two signs of the real-part decomposition have
factor 1/2 and coefficients b and its complex conjugate. Discarding
their moduli leaves exactly the positive route: sample the complete
physical mark, select theta from Gamma_(r,w), terminate with its missing
mass, and choose a fair sign.

The total positive symbol is at most |eta|^sigma. Recording the
physical interaction time r and the chosen frequency updates
S by e xi and Z by e(zeta+r xi), which is precisely PTF's shift rule.
The older free frequency remains t k+Z-u(k+S). Every sampled vector
is finite because the frequency space is R^(2d); no moment of that
vector is used by the uniform affine estimates.

Under the reference, Gamma_(r,w) is a function of recorded output
only. It is the SAME kernel on the true and reference sides, even
when singular as a frequency measure. Thus it neither changes the
conditional uniform external-time interval nor adds a likelihood
factor. PTF's first-clock width debit, later Whitney bounds, joint
likelihood moments and suffix summation all pass to these kernels.
Their proofs use conditional integration and Tonelli, not counting
finitely many frequency labels.

The direct finite-order Fubini calculation and the independent
positive mass bound identify the summed majorant with a bound for
the same actual law. The positive power conclusion therefore follows
with the stated representation-independent constants.

## 3. Conditional all-mark passage

FMR5 is an explicit extra hypothesis on the resulting full row. The
frequency moment FMR6 is sufficient for it by
|exp(i theta.z)-exp(i theta.z')|<=|theta||z-z'| and integration against
|b|Gamma. A moment representation is not necessary if FMR5 holds by
another argument.

Multiplying Gamma by 1_(|w|>delta) restores exactly the a_0 baseline
below delta and produces a finite physical support. Both rows retain
the same state Lipschitz constant and full receiving tails. The
audited original-even MTS coupling therefore gives FMR8 for each
fixed Fourier output, uniformly in physical time and deterministic
initial state.

Integrating against an arbitrary finite signed initial measure and
passing to the limit proves FMR2 on the full law. No uniformity of the
approximation rate as the individual Lipschitz constant varies is
needed: that constant is fixed during each actual-law limit, whereas
the inherited final estimate has constants independent of it. The
small-ball estimate is proved afterward from the limiting law's own
Fourier transform, so no ball supremum is passed through weak convergence.

## 4. Rescaling and exact exclusions

Kinetic/Galilean changes push the frequency kernel through the relevant
linear frequency map and multiply b by a unit base-point phase. This
preserves the mass bound, |b|<=1, original mark evenness and measurability.
A finite state Lipschitz constant remains finite on each transformed
time strip. The same structural kinetic-scale conclusion follows.

The uniform Fourier-variation representation is a substantive extra
assumption. The note correctly does not identify it with an arbitrary
bounded state-dependent multiplier. The theorem remains a single-mode
and small-ball power bound, without a common frequency-block estimate,
arbitrary-set absolute continuity, colored overlap, total variation
continuity or the unrestricted Holder conclusion.

The finite-activity theorem and the FMR5-conditional full-activity
corollary are both supported as written. No revision was required.
