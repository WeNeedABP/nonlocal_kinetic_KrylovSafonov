# Audit of common-outgoing-row conditional translation smoothing

Date: 2026-11-15 UTC. Auditor: `/root/spatial_trace`.

Candidate: `../notes/alternate_outgoing_common_row_conditional_translation_tv.md`,
OCT v1, clarified Git blob
`744bc937b6e4bc4c90ce2664e8ed9da526637ea1`.

Verdict: **CHECKED / NO_GAP_FOUND** for OCT4--OCT5 and the stated
conditional-C counterexample exclusion. The new theorem retains the
audited NDF/LTF input and its literal common-Markov hypothesis. It is
not a theorem for general separate `(t,x,v)` dependence.

## Exact sources reopened

I read the following complete inherited sources and materialized their
exact UTF-8 bytes from the launch baseline, verifying their Git blobs:

- `../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
  `0f184cb691962419934f90accfa723bed27e1a36`;
- `../../2026-10-28-continuation/coupling_time_dependent_linear_transport_fourier.md`,
  `967f32cd70df5c97f3097277d9c38ce60f505ead`;
- its `coupling_time_dependent_linear_transport_coupling_audit.md`,
  `f1370f1ec3659db817b98c12ecdbbd9431db16eb`;
- `focal_kernel_exact_holder.md`,
  `b76783d4bd6fa256cbd3e6757b4735d948f180ff`;
- `normal_focal_kernel_exact_holder.md`,
  `9e7210dadbf55a100d7afb4a9daf27231bc290d5`;
- `normal_focal_holder_coupling_audit.md`,
  `b158ddb7da749edd66f2c6afebbb530456cafe5b`.

The original FTS/FTA scope and endpoint arguments were already read
for my TFO investigation. Their source identities are retained in OCT.
This audit does not independently rerun every earlier sharp-failure
reduction used by FPH/NFH; their cited audited interface is retained.

## 1. The actual common process and normalization

The clarified OCT1 now expressly assumes one common Markov family for
Y, not merely strong Markovness of the phase process. This distinction
is necessary under possible weak nonuniqueness. It is verified by the
specified smooth finite-interlacing construction: after the deterministic
outgoing transformation, the noise and proposal acceptance depend on
time, Y and its mark, without a separate current-velocity argument.

The pathwise identity `dY=(T-t)dV` follows from exact kinetic transport.
On each buffered interval it preserves zero symmetric-truncation drift:
the difference of two symmetric truncation conventions is an odd
integral on a finite symmetric annulus. The jump row in OCT2 is correct.

With `t=s+Hr`, dividing Y-y by `H^(1+1/sigma)` gives multiplier
`(1-r)^sigma kappa(...)`. On `[0,1/2]` its bounds are
`2^(-sigma)lambda` and Lambda. The powers of H cancel exactly.
Integration by parts for the cadlag semimartingale gives

    C_(s+Hr)/H^(1/sigma)
       = Z_r/(1-r)-int_0^r (1-u)^(-2)Z_u du.

There is no term involving the absolute starting y. The deterministic
transport matrix `(1-r)^(-2)I` and its derivative have fixed bounds
on this interval, and its smallest singular value is at least one.
Thus LTF applies with structural constants.

The LTF object is indeed a complex measure in the TERMINAL Z variable.
Its total variation bound is uniform over every bounded measurable
terminal-Z test. It is stronger than a scalar characteristic-function
bound, and supplies exactly the estimate OCT7 needs.

For the tail estimate, the weight in A is positive and has integral one
on `[0,1/2]`, so `|A|<=sup|Z|`. NDF's full stable maximal bound applies
for every sigma in `(0,2)` without a first-moment assumption.

## 2. Measure-valued inversion

Let `Q^xi(dz)=E[e^(i xi.A)1_(Z in dz)]`. For every xi,xi', the
total variation difference is bounded by
`E|e^(i xi.A)-e^(i xi'.A)|`. Bounded convergence proves norm continuity.
A continuous image of separable Euclidean space has separable range,
so the nonseparability of the full measure Banach space causes no
Bochner-measurability difficulty. OCT7 gives integrability of Q and
of every polynomial frequency factor times Q.

Consequently the proposed inverse Fourier integral defines a continuous
finite-complex-measure-valued F(b), with the asserted derivative bound.
To check positivity and identify the joint measure, multiply Q by a
Gaussian Fourier cutoff. Its inverse is the positive measure-valued
density of convolution of the actual joint law in A alone. Dominated
convergence using the integrable TV majorant gives convergence to F,
uniformly in b in total variation. Thus F(b) is positive for every b.
Scalar Fourier uniqueness on terminal-Z measurable sets identifies
the measure on rectangles, and hence the complete joint law. This
also gives `int ||F(b)||_TV db=1`.

No terminal-Z Lebesgue density, reference marginal, or conditional
independence is introduced. In particular a singular Y marginal is
compatible with the entire argument.

## 3. Full-tail translation bound and exponent

For a shift eta, the TV norm of the translated joint measure is the
integral of the measure-kernel TV difference. On `|b|<=R`, the Bochner
derivative bound and the fundamental theorem of calculus give
`C|eta|R^d`. On the complement, positivity bounds the norm by the two
tail masses. For `R>=2` and `|eta|<=1`, these are at most
`C R^(-sigma)` by OCT8. Thus

    ||mu-translation_eta mu||_TV
                    <= C[|eta|R^d+R^(-sigma)].

The choice `R=max(2,|eta|^(-1/(d+sigma)))` gives exactly
`gamma=sigma/(d+sigma)`. The remaining compact range of eta is paid by
enlarging C, using TV at most two for probability measures.

At the midpoint the map

    (A,Z) -> (y+H^(1+1/sigma)Z,
                         H^(1/sigma)(2Z-A))

is a Borel bijective linear-affine transformation. It preserves total
variation. Translation of A by eta translates the second output by
`-H^(1/sigma)eta` while keeping Y fixed. This verifies both the sign
and the factor `|delta|/H^(1/sigma)` in OCT4.

## 4. Continuation, conditional kernels, and focus

The future transition of (Y,C) from the safe midpoint has the form
`(y,c)->(Y_t,c+increment)` driven by the same Y family. Its kernel
commutes with translation of c. Markov contraction therefore propagates
the midpoint joint-TV bound to every later buffered endpoint, without
conditioning on a future Y value and without requiring a density.

For the actual original smooth full row, physical V has a finite cadlag
endpoint, and X is its continuous time integral. Therefore
`(Y_t,C_t)->(X_T,V_T-a)` as t approaches T (a deterministic-time jump
has probability zero under the absolutely continuous compensator).
Weak lower semicontinuity of total variation passes the same bound to
the endpoint. This step does not require an estimate on the transformed
factor `(T-t)^(-1)` near zero.

Both compared measures have the same Y marginal. On a standard Borel
product, total variation disintegrates as the integral of the conditional
TV norms; equivalently use measurable Hahn decompositions of the kernel
difference. This proves the equivalence of OCT4 and OCT5. The terminal
payoff estimate follows directly from the declared TV convention.

## 5. Historical scope and remaining obligation

FPH and NFH explicitly assume the same absence of a separate current-v
argument. Their proper-class conclusions are stated for the complete
classical target, with the normal-matrix and fixed-similarity qualifications
retained exactly. OCT's broader-class discussion agrees with these sources.
In particular OCT4 is a new direct law-level translation bound, not a
replacement proof of every inherited classical reduction.

The FTS realizability observation is also valid in its stated form. Two
compatible laws with the same initial distribution and different terminal
spatial distributions are separated by some smooth compactly supported
terminal payoff. A single bounded global classical backward solution,
continuous to that terminal payoff, would give the same expectation under
both laws by localized Dynkin. Boundedness removes localization and then
the terminal trace limit. Thus the two weak constructions cannot silently
be promoted to that one common classical realization.

For a general native row with independent x and v dependence, Y's
continuation can depend on the hidden C coordinate. The translation
commutation used above then fails. OCT does not bound the BSL spatial
root increment or prove BFT's native exact-fiber tail condition.

Fixed research window: 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC.
