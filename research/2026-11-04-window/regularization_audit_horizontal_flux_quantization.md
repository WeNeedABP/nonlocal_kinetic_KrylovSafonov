# Independent audit of the predictable quantization obstruction

Date: 2026-11-04. Reviewer: `/root/kinetic_regularization`.
Candidate: `challenge_horizontal_flux_quantization_counterexample.md`,
frozen Git blob `a39af40760823deb81aa0d9886d1a556b21263e0` (HQC).
Review provenance: independent reconstruction of the conditional-mean
transport, carrier separation, decoder approximation and current moments.
Verdict: **NO GAP FOUND** in HQC1--6. It is a counterexample to the stated
larger class of local horizontal-flux rigidity, not to VOF's exact package
or to the original nonlocal kinetic problem.

## 1. Predictable slopes and their cost

There are countably many finite histories of velocity cube indices.
Their conditional means S_k therefore have countable ranges. Since
the most recent cube is known, both V_(kh) and S_k belong to its closure;
the squared conditional error is at most d h. Brownian increments after
kh have conditional mean zero and variance 2d(t-kh), giving HQC6.
The slope uses only the left grid endpoint. Its use does not anticipate
future Brownian increments.

The identity E[V_t|G_k]=S_k holds because G_k is contained in the
Brownian past at kh. The entire position X_t^i is G_k-measurable
within that interval: every earlier slope is measurable in G_k as
well. These facts verify both adaptation and the conditional cancellation
used later. The conditional means also form a discrete-time martingale,
but the transport slope held between grid points is not a martingale
with an elliptic covariance density in ordinary time.

## 2. Carrier separation holds in every dimension

For each fixed grid interval, the possible intercept/slope pairs are
countable. A same-slope intersection between the two shifted carriers
can persist throughout the interval only when the offset equals one
of their countably many intercept differences. The chosen c_n avoids
all such differences. Any two distinct-slope affine graphs intersect
at at most one time, also in d>1. Taking the countable union proves
disjointness for almost every time.

The graphs are Borel. The time-integrated laws give no mass to the
countable exceptional time slices. Removing their intersection gives
disjoint Borel carriers of full measure. Finite Radon inner regularity
then gives disjoint compact subsets with arbitrarily small lost mass.
Because the compacts are disjoint, their Euclidean distance is positive;
a smooth function can separate them while remaining between zero and
one. This proves the common continuous (indeed smooth) x-only decoder.
Neither density of the countable carriers nor their intersections at
exceptional times invalidate this integrated approximation.

An independently added velocity observation has no effect on that
decoder. For each fixed n, arbitrarily small spatial observation then
preserves its expected loss by bounded dominated convergence. This is
exactly the nonuniform spatial-smoothing scope allowed in VOF.

## 3. The equation and both moment identities are correct

For the adapted pair dX=S(t)dt, dV=sqrt(2)dW, Ito's formula followed by
convolution gives

    partial_t rho+v.grad_x rho=Delta_v rho+div_x B,
    B=E[(v-S)q_eta(x-X)p_zeta(v-V)].

The sign of the horizontal current agrees with HQC1. X and V are
continuous at grid times, so the equation has no time atoms there.
The changes in S affect only a dt-density transport coefficient.

Conditional Cauchy--Schwarz gives the claimed action bound. After
integration in v, the independent observation noise has zero mean;
conditioning the remaining term on G_k proves int B dv=0 exactly.
For the first moment, the same calculation gives

    int v tensor B dv
        =zeta^2 Sigma_p m+E[Cov(V_t|G_k)q_eta(x-X)].

The latter matrix is positive, is bounded above by C_d h m I, and
h/zeta^2 tends to zero for zeta=h^(1/4). No antisymmetric component
or negative error was dropped. The extra conditional variance remains
nonzero; the exact VOF first-moment equality is not claimed.

For smoothness one can, as the construction permits, choose Gaussian
q and the indicated rational heavy-tail p. Their bounded derivative
and integrability properties justify differentiation under expectation.
This harmless explicit choice avoids depending on unspecified derivative
behavior of a completely arbitrary smooth probability density.

## 4. The obstruction applies to weak-limit and moment-only shortcuts

The initial offsets and both observation widths tend to zero, and
second moments stay bounded. Thus both tag laws converge initially
to the same point. Nevertheless the common decoder remains faithful
throughout the time-integrated unit strip while horizontal action
vanishes. In particular weak convergence to a local kinetic diffusion,
or the first few asymptotic moment conditions on B, cannot by itself
pass decoder purity.

The exact VOF posterior current is not realized: in HQC, the Brownian
velocity being observed differs from the conditional-mean slope that
transports X. The latter has deterministic-grid jumps and no uniformly
positive covariance per unit ordinary time. The candidate keeps both
distinctions visible. Consequently this valid obstruction leaves the
original actual-law posterior package open.

## 5. Additional quantitative observation, separate from the audit verdict

The following consequence sharpens why an approximate posterior match
alone would not repair the larger-class theorem. Take the rational
heavy-tail p used in VOF and zeta=h^(1/4). Conditional on G_k, write

    D_t=V_t-S_k=(V_(kh)-S_k)+(V_t-V_(kh)).

The first term is bounded by sqrt(d h), the second is an independent
centered Gaussian with covariance at most 2h I, and E[D_t|G_k]=0.
The relative second-derivative and shift bounds of p_zeta give

    |p_zeta(y-D)-p_zeta(y)+D.grad p_zeta(y)|
       <=C |D|^2 zeta^(-2) exp(C|D|/zeta) p_zeta(y).

Since zeta>=sqrt(h), its conditional expectation is at most
C h zeta^(-2)p_zeta(y), uniformly in the cube history and y.
The linear term cancels. Therefore

    |E[p_zeta(v-V_t)|G_k]-p_zeta(v-S_k)|
                       <=C(h/zeta^2)p_zeta(v-S_k).          (HQC-A1)

Multiplication by the nonnegative G_k-measurable spatial kernel and
expectation show that HQC's observed densities are uniformly relatively
close, with error O(sqrt(h)), to a fixed-kernel observation of the
latent pair (X,S). That pair has the correct kinetic identity dX=Sdt,
but its velocity covariance is concentrated at deterministic grid times.
Thus an asymptotic posterior-kernel approximation cannot replace the
actual ordinary-time covariance hypothesis either. This additional
calculation is not a claim that HQC satisfies the exact VOF input.

