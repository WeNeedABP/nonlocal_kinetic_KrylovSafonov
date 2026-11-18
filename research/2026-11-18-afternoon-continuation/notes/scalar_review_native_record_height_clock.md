# Independent audit of the native record-height clock

**SC-FRC30-A1. 18 November 2026.**
Reviewer: /root/repository_identity.

Verdict: **NO_GAP_FOUND in FRC30 v1's stated auxiliary conclusions.**
The signed dilation comparison remains explicitly open.

Audited complete source:
[forecast_record_height_clock_and_receiving_reserve.md](forecast_record_height_clock_and_receiving_reserve.md),
FRC30 v1, blob 4c2b5dc7289632d098e57b468e03d6ef31b0066c.
The complete PCM30 v1 (9bbea091aa535bb5df6aa661aa952f50c62ba3b1)
and HKS30 v1 (6530a02272d4911661cf1c7526ca4187ebf4bc43) were also
read, together with the already reviewed CPB, FLG, GBC, and DTC
interfaces. The FQS full-mark/fine-profile premise is used within
its separately audited stated scope, not reproved here.

## 1. The actual maximum is paid by optional stopping

For H=H0+M-K+E with K increasing and H>=-O_*, stopping at first
positive threshold u or the genuine original stop gives

    u P(sup H>=u)<=E H0^++E O_*+E E_S.

If necessary use thresholds increasing to u to remove the harmless
distinction between a supremum and an attained maximum of a cadlag
path. Actual negative terminal overshoots are retained. Integration
of min(1,C alpha/u) gives

    E min(g,sup H_+)<=C alpha[1+log_+(g/alpha)].

This uses the native near-nonnegative supermartingale structure;
it does not invoke a false general L1 maximal inequality.

The record J is bounded increasing and cadlag. Therefore its
continuous part and the sum of its positive jumps are legitimate
finite-variation terms. The clock C=K+J is increasing but need not
be continuous.

## 2. Joint jump algebra and the receiving birth

At a true jump, C'=C+Delta J. Exact addition and subtraction of
G' L(s',C) splits the current into the fixed-old-clock PCM expression
and

    G'[L(s',C+Delta J)-L(s',C)]>=0.

The inequality follows from monotonicity of the clock saturation
in C. The factor is genuinely the receiving G', not the sender G.
The old C is frozen only in the first term; no part of the new
record is omitted.

There is no missing linear compensation of Delta J. Its jumps are
being treated as actual finite-variation increments, while the
linear Delta s term is the compensated physical-height martingale
increment. At fixed finite cutoff/localization the split is ordinary
Ito algebra; the nonnegative births can then be retained in the
full-mark limit.

If s'<=0, both the receiving loss and birth vanish. FRC correctly
does not infer a positive payment from every record event.

## 3. Continuous directions and static faces

Since ds=dK-dM-dE and dC^c=dK+dJ^c, the continuous clock contribution is

    (L_s+L_C)dK+L_C dJ^c.

Differentiating the positive shift mixture gives exactly FRC10.
Both coefficients have the stated sign, and the PCM native K
amplification remains at the same current clock C.

For the static interpolation, 2 chi m<=1 and Cauchy give

    E[C^(chi m) Z^(m(1-chi)) Theta]
       <=(E C)^(chi m)
                    [E Z^(2m(1-chi))Theta^2]^(1/2)
       <=C[alpha log(2+A)]^(chi m).

The raw factor uses only the already available finite moments.
The current minimizer for each interpolated objective is retained,
so the KKT estimate yields the claimed excess factor
(log(2+A)/A)^chi with its positive risk power. Continuity of C
is not required for this static argument.

Minor wording clarification: the literal definition gives
J0=min(g,H0^+). On the retained live birth states H0<=g, so
J0=H0^+ as used in the coarse-face discussion. All stated bounds
also hold with the literal capped value.

## 4. Honest combined-clock killing

For tau_C=inf{C>=alpha A^c}, the first-moment estimate gives
P(tau_C<=T)<=C A^(-c)log(2+A). This stop may occur at a real
record jump, and FRC keeps its actual receiver.

Inside the declared phase fence the fixed-q receiving loss is
uniformly bounded for every decision, independently of the size
of C's overshoot. Outside the fence its original q-th raw growth
is paid by the true phase-tail moment. The one finite-removal
secant can therefore be integrated in the output by normalization.

For the SAME law and stop across prospective horizons, Tonelli and

    integral_(T>tau)(T-tau)^(-gamma)dT<=C_gamma,
                       gamma<1,

give the advertised additional sink price. No age-minus-one factor,
rare-channel conditional moment, or outer-concave secant is inserted.
A simultaneous birth and removal is kept once: its positive jump
term is followed by the real removal secant.

On every retained live state, H^+<=J<=C<=c0. The HKS three-case
relative-gain estimate applies with C in place of K and the declared
cutoff N; it still multiplies the actual dK-weighted population.

## 5. Unpaid obligation

The source has gained honest positive record terms and controlled
faces/receivers. These facts alone do not bound the later auxiliary
dilation. In particular the small static excess is not an upper
bound on its unsigned age integral, and the inverse-kernel exponent
below one is not the full frozen Gaussian comparison obstructed by
GCO. FRC keeps those distinctions correctly.
