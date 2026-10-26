# Independent audit: positive-envelope gain with a time-measure source

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen source, provenance, and verdict

The complete reviewed source is `measure_source_positive_gain_20261025c.md`,
Git blob `7e5cd13368f1e5ef8a5d48fdc22084c57fe5305e`, verified from local
bytes with `git hash-object --no-filters`. It remained unchanged during
review. Dependencies are the already independently reviewed endpoint
averaging lemma CIW3 and positive-envelope lemma PEG, at blobs
`f959beb32d7a3d1829592ef7bb332c602b36dae5` and
`46b8be9ea1b25188a2e3fdca1a79bae410abfa72`, respectively.

This reviewer reconstructed the new Hilbert-valued measure estimate,
including its measurability and order of norm integration, and checked
the unchanged positive-envelope steps against their hypotheses. No
source or shared checkpoint was edited.

**Verdict: NO_GAP_FOUND for MPG1--4.** The result is an abstract
integrability lemma with explicit energy, transport-source, domination,
and endpoint assumptions. It supplies no such assumptions for arbitrary
forward kinetic laws and makes no original-target conclusion.

## 1. Endpoint extension and the Fourier resolvent

Zero extension in time changes the source to H1_I dt plus
nu=mu+g_a delta_a-g_b delta_b. The endpoint signs are correct for
the distributional derivative of the interval indicator. The finite
Hilbert variation is at most

    ||mu||_M+||g_a||_2+||g_b||_2.

The ordinary L2 source and g terms in the resolvent calculation remain
exactly those of CIW3. At high spatial frequency, with
A=|xi|^(s/(1+s)), their bound gains
|xi|^(-1/[2(1+s)]), which is sufficient for
beta=s/[2(1+s)] because 0<s<1. At low spatial frequency the moment is
bounded directly by ||phi||_2||g||_2. No estimate of a low-frequency
Fourier transform of the time measure is necessary.

The new term is the action of
R_(tau,xi)(v)=phi(v)/(A+i(tau+v dot xi)) on the Fourier transform of
the time measure. It is enough to establish a uniform operator bound
for one Hilbert vector located at one time, then integrate that bound
against the variation measure.

## 2. Exact time-atom operator bound

For h in L2_(x,v), fixed time r, and fixed xi with |xi|>=1,
Cauchy--Schwarz in v gives

    integral_tau |integral R_(tau,xi)(v)e^(-ir tau)
                                      h_hat(xi,v)dv|² d tau
      <=||h_hat(xi,.)||_2² integral_tau ||R_(tau,xi)||_2²d tau.

Tonelli and translation of the scalar variable tau show that the last
integral is

    integral_v |phi(v)|²
       integral_tau [A²+(tau+v dot xi)²]^(-1)d tau dv
       =(pi/A)||phi||_2².

Multiplication by |xi|^(2 beta) cancels A^(-1) exactly. Integrating
over xi gives a bounded linear operator T_r from L2_(x,v) to
L2_(tau,xi), after inclusion of the high-frequency multiplier,
with norm at most sqrt(pi)||phi||_2, uniformly in r. Fourier
normalization can change only the common harmless convention constant.

This order is important: both Fourier variables have been integrated
for each Hilbert vector before the time variation is taken. There is
no unsupported bound by a pointwise-in-xi supremum of the measure's
Fourier transform, and no square-summability assumption on its atoms.

## 3. General finite Hilbert-valued measures

The Hilbert space L2_(x,v) is separable and has the Radon--Nikodym
property, so a finite-variation vector measure has a Bochner polar
representation nu(dr)=h_r|nu|(dr), with ||h_r||_2=1 almost everywhere
on the nonzero part. The expression T_r h is strongly continuous in r
for each fixed h: it is multiplication of T_0h by e^(-ir tau) in the
target L2 space. Its operator norm is uniformly bounded. Hence
r -> T_r h_r is strongly measurable, and it is integrable against
|nu| in that target Hilbert space.

The Bochner triangle inequality now gives

    ||integral T_r h_r |nu|(dr)||_L2
       <=sqrt(pi)||phi||_2 ||nu||_M.

Testing against smooth Fourier functions identifies this Bochner integral
with the distributional resolvent contribution of nu. Equivalently one
can approximate the polar density by simple Hilbert-valued functions
and the time-dependent operators strongly on compact time intervals.
One need not, and in general cannot, approximate every continuous
measure by atomic measures in total variation. The proof requires only
the displayed Bochner approximation and norm estimate.

The argument handles atomic, absolutely continuous, and singular-continuous
time measures uniformly. In particular H1 dt has variation
||H1||_(L1_t L2_(x,v)), so the claimed L1-source specialization is exact.

Combining this with the unchanged resolvent terms proves MPG2.3 with
the stated dependence on the C1 and L2 size of phi. For a velocity
mollifier of radius epsilon, these constants have the same
epsilon^(-d-1) upper bound as before; translation of the center does
not change the bound.

## 4. Positive domination and the homogeneous gain

Velocity mollification, localization to a finite velocity ball, and
the separate x and v Sobolev estimates give

    ||chi S_epsilon g||_(Lp0)<=C epsilon^(-(d+1))N,
    p0=2+2 beta/d.

The time-supremum L2 input is still supplied by g, not by any regularity
of a weight or of the measure source. Positivity of the mollifier and
f<=g give S_epsilon f<=S_epsilon g. The velocity H^s estimate gives
||f-S_epsilon f||_2<=C epsilon^s N.

Consequently the same union of level sets as PEG yields

    |{f>2Ny}|<=C[y^(-2)epsilon^(2s)
                        +y^(-p0)epsilon^(-(d+1)p0)]

for y>=1. Balancing at
epsilon=y^(-(p0-2)/((d+1)p0+2s)) gives precisely

    q_star=2+2s(p0-2)/((d+1)p0+2s)>2.

The ordinary L2 bound handles thresholds below 2N. Layer cake is
finite for every 2<p<q_star and gives ||f||_p<=C N. Thus the extension
preserves both the positive exponent and homogeneity in all data,
including the variation norm. It introduces no additive constant or
factor depending on the number of source atoms.

The constants needed on time intervals of length at most one are
uniform as the interval shrinks: the only finite-length factor in
the norm conversion is ||g||_2<=|I|^(1/2)||g||_(L-infinity L2).
This is consistent with the subsequent finite-partition application.
