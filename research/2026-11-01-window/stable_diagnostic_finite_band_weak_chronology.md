# A weak finite-band moving-label chain rule from actual Campbell traces

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: proof of the finite-band weak premise used by FCB/PBC;
independent stringent audit requested. Fixed-lag restrictions are initially
asserted for almost every lag, which is sufficient for the selected
diagonal sequence below. No continuity in a counterfactual inserted
atom's time, phase-only Markov property, or zero-blur current limit is used.

## FWC1. Fixed actual law and finite selected band

Use the RSG actual fresh-category construction on [0,T]. Reveal a finite
B time/q band with intensity ds nu(dq), lambda=nu(total)<infinity.
Its full clock C is Poisson. Under full-clock enlargement the remaining
physical compensators survive, are increment-even, and have the actual
uniform second-moment bound int |w|^2 K_s^rem(dw)<=C2. The original
physical/control law is kept fixed; omitted B points are remaining
physical events. The velocity is a pure-jump semimartingale with zero
canonical symmetric drift, and X'=V. Assume sup_s E|V_s|^2<infinity,
as in the actual upper-q/initial restriction used in PBC.

The finite A count weights are the actual cadlag processes G_t,Z_h(t),
with 1<=G_t<=2 and 0<=Z_h(t)<=G_t/h. Their terminal variations have the
usual finite-A birth/flag terms and the recent death -Z_h/h. Their
conditional predictable incoming rates are bounded under the full B
clock, as in RSG. The source rule is invariant under the fresh B/REST
classification. Physical B events change neither weight at their own
time. This is exactly the convention used in FCB/PRV/TSO.

Fix positive spatial covariance epsilon, positive temporary velocity
covariance delta, and rational radius R. Use the observation kernel
from TTH with future Gram built from the revealed clock in (s,t].
The cutoff band and all these parameters remain fixed while physical
times vary. The base convolution kernel K_base is positive and has
finite L1 derivatives through second order. Those derivative norms
bound the derivatives of every further Gaussian convolution.

All statements below concern integrals against compactly supported
time tests in 0<s<t<T. Finite-clock conditional expectations may be
chosen using the joint observable cadlag path (X,V,G,Z_h) and the
standard B configuration space. No regular conditional law on a
possibly nonstandard control space is required.

## FWC2. Full-clock conditional pairs have actual one-sided traces

First fix terminal t and one of the bounded payoffs Y=G_t,Z_h(t).
Under the filtration enlarged by the full B clock, let

    M_s^Y=E[Y | original/A history through s, C].

It is a bounded square-integrable martingale. In particular
E sum |Delta M_s^Y|^2<=E Y^2, also conditionally on C because C is
present at time zero in the enlarged filtration. This conditional
energy identity does not require a conditional control-path law.
The full-clock conditional observed
density is

    u_s^C(y)=E[Y K_s^C(y-(X_s,V_s)) | C].           (FWC1)

Although C was initially taken on [0,T], its part after t may be
integrated out here. RSG's future B increments after t are independent
of the complete original/A history through t (including the B past).
The payoff Y, the state at s, and the kernel using (s,t] are measurable
from that history and C through t. Hence FWC1 depends only on C_(0,t],
which is the clock decomposed into eta and omega in the Janossy formulas.

Between scheduled B times, apply the semimartingale product formula
to M_s^Y K_s^C(y-(X_s,V_s)). Its stochastic-integral terms have zero
conditional expectation. Its continuous physical motion costs in
integrated absolute value at most

    ||grad_x K_base||_1 E integral |M_s^Y V_s|ds.

Symmetrizing the actual remaining row bounds its predictable jump
term by C2 ||D_v^2 K_base||_1 E integral |M_s^Y|ds. The exact optional
jump covariance is retained, not replaced by a predictable endpoint
weight. Its absolute integral is bounded by

    E sum_rem |Delta M_s^Y| ||Delta_w K_s^C||_1
      <=||grad_v K_base||_1
          (E sum |Delta M_s^Y|^2)^(1/2)
          (E sum_rem |w_s|^2)^(1/2)<infinity.       (FWC2)

Continuous martingale covariation is zero because the physical
position has finite variation and the velocity has no continuous
martingale part. The changing future covariance has an ordinary
between-atom derivative bounded by C_T sum_C q. Placing its two
derivatives on K_base gives another integrable L1_y drift.

The remaining covariance jump measure has an L1 density in (s,y,C).
Indeed the conditional remaining jump compensator has ds as its time
factor, each observed jump increment is an L1_y density, and FWC2
makes its dominating expected absolute measure finite. Scalar
Radon--Nikodym and Fubini on this product space give the density.
This is an explicit scalar-measure argument; it does not infer a
Banach-valued density merely from a total-variation bound.

It follows that u_s^C has an L1_y absolutely continuous representative
between its finitely many scheduled clock atoms, with an integrable
derivative after averaging C. At a scheduled atom (r,q), its two
traces are exactly

    u_(r-)^C(y)=E[Y K_(r-)^C(y-Z_(r-))|C],
    u_r^C(y)=E[Y K_r^C(y-Z_r)|C].                  (FWC3)

Here Z=(X,V), and K_(r-) includes the impending q Gaussian while K_r
does not. Cadlag physical paths, the actual pre/post jump, bounded Y,
and L1 translation continuity justify these traces. They are actual
Campbell traces when the clock is integrated. No evaluation of a
conditional version on an unsupported inserted history occurs.

The same construction is made for both population components. Integrating
the preceding estimates over terminal t gives finite bounds on compact
subtriangles; the terminal payoffs are uniformly bounded at fixed h.

## FWC3. Past labels are averaged before the nonlinear entropy

Write eta for past B points in (0,s] and omega for future points in
(s,t]. For fixed future omega, the actual future-only observed pair is
the past Janossy average

    b_s^omega=e^(-lambda s) sum_(k>=0) (1/k!)
       integral_((0,s]xQ)^k u_s^(eta union omega)
                                      product_i dr_i nu(dq_i). (FWC4)

This is the tower property and independence of the disjoint Poisson
time restrictions, not a Markov assertion about the physical state.
In particular H is applied AFTER this average.

Differentiate FWC4 weakly in s. The full-clock between-atom derivative
supplies its interior term. The exponential factor supplies
-lambda b_s^omega. The growing past simplex supplies

    integral Mqplus(s,omega) nu(dq),

where Mqplus is the past-averaged ACTUAL post trace FWC3 at a current
q point, with that point absent from the outgoing observation.
This weak Leibniz formula requires only the proved traces: integrate
against a compactly supported scalar time test, apply ordinary
one-dimensional integration by parts along each fixed full clock
curve, and then apply Fubini over its point times. The boundary
is s=r with the post trace. No derivative in the point coordinate r
and no continuity as a forced atom time varies is required.

Every past/simplex boundary is integrable: weights are bounded, kernel
mass is one, and the expected finite-band number of points is finite.
The derivative bounds from FWC2 justify the interior Fubini sums.

The future-only entropy is

    F(s,t)=e^(-lambda(t-s)) sum_(j>=0) (1/j!)
       integral_((s,t]xQ)^j H(b_s^omega)
                                      product_i dr_i nu(dq_i). (FWC5)

The cap 0<=n<=m/h is preserved by all conditional averages. On that
cone the two derivatives of the psi perspective are bounded:
DH_n=log(1+r) and DH_m=log(1+r)-r. Thus H is Lipschitz in the two
L1 densities and the ordinary scalar chain rule applies to their
absolutely continuous representatives, followed by Fubini in y.
This justifies the entropy derivative inside each open simplex.

## FWC4. The exact survival/deletion term follows from weak Leibniz

In FWC5 the future exponential contributes +lambda H(M0), where
M0=b_s^omega is the no-extra-current-point pair. The shrinking future
simplex has the negative incoming boundary

    -integral H(Mqminus(s,omega))nu(dq).

Its trace is the PRE trace FWC3: a future point reaches the current
time from above, so its Gaussian observation is still included.
Combine these terms with the past-mixture derivative in FWC3. The
entire B-clock contribution to the weak current-time derivative is

    integral {DH(M0)[Mqplus-M0]
                         -H(Mqminus)+H(M0)}nu(dq). (FWC6)

The terms -M0 and +H(M0) are the two Poisson survival terms. They
can cancel by homogeneity after the calculation, but are retained
here to identify the exact moving-label balance. Expanding the
Bregman definition gives equivalently

    integral {DH(M0)[Mqplus-Mqminus]
                          -B_H(Mqminus||M0)}nu(dq). (FWC7)

This is precisely MFC/FCB's differential formula, now as a weak
identity obtained from actual pre/post Campbell traces. In particular
the outgoing past label has been forgotten; no full-horizon labeled
entropy has been substituted for FWC5.

The transport, covariance and remaining-state interior terms are
those of the same full-clock product formula, paired with DH(M0)
AFTER the past average. The moving future covariance has TTH's
Gaussian/transport cancellation. The interior current left over is
P_R+P_delta, where P_delta is the additional current of the STATIC
temporary velocity Gaussian. It is not part of the moving covariance
characteristic. Its integrated absolute value is at most
C_(epsilon,h,R) delta by the rational velocity-score and fixed-epsilon
spatial-score bounds of PBC4. The resulting current derivative is
FCB2--3 with this explicitly retained device term, including the
actual terminal-Doob postweight at A and B state events and the bare
incoming-prior Bregman. Source marks and all original row responses
are unchanged by this argument.

## FWC5. Terminal derivative, weak regularity, and good lags

At fixed current s, the actual terminal weights have their stated
finite-A compensator/death variations. Conditional projection gives
T_weight with its incoming future source values; bounded rates give
an integrable time density. A newly added terminal B point changes
neither G_t nor Z_h(t), so its conditional prior is unchanged. Its
only observed effect is the common tilted Gaussian addition. The
future Janossy addition and its no-event probability therefore give

    partial_t F=T_weight-L_tilt                   (FWC8)

as a weak identity. This uses causality at the ACTUAL non-A terminal
point, not an independent continuation. Existing future observation
directions are fixed when s is fixed.

At the fixed positive bases and finite selected intensity, all terms
in both weak partial derivatives are locally L1 on 0<s<t<T. For the
current, the Gaussian spatial-score moments, bounded ratio, and
physical second moment give the same product integrability as PBC3.
Finite B intensity bounds the remaining entropy boundary terms.
The estimates FWC2 and the bounded terminal sources pay the other
terms. Hence F belongs to W^(1,1)_loc on this open time triangle.

Absolute continuity on lines in the direction (1,1) gives, for
almost every ell>0, the actual fixed-lag weak identity with derivative
partial_s F+partial_t F along t=s+ell. This is the FCB4 identity with
the displayed P_delta term retained before PRV/TSO/RFS assembly; PBC
removes that term only after taking the full-clock limit. We do not infer a trace identity
on every preassigned diagonal merely from two-dimensional Sobolev
regularity.

This almost-everywhere statement suffices for the final diagonal
selection. Choose a deterministic dyadic strip [a_j,2a_j] and fix
Q_j=Q0 a_j^(2/sigma) BEFORE selecting its lag. For this fixed upper
cutoff, intersect the full-measure good-lag sets for the countably
many increasing finite q bands and the countable positive observation
variances used in the argument (in particular the delta-removal sequence,
and any chosen epsilon sequence). Choose ell_j in this intersection
and in [a_j,2a_j].
The scale Q_j is comparable to ell_j^(2/sigma), so DGI/RFS constants
remain uniform. PBC's subsequent product-space convergence may be
restricted to the same further full-measure good-lag set by Fubini.

Apply the positive-blur passage at those lags, then remove delta as
specified there. FCL identifies entropy values along ANY such
ell_j decreasing to zero. This selection avoids both a changing-cutoff
derivative and an unjustified arbitrary-diagonal trace. It still
supplies no epsilon-uniform physical-current limit and no strict
entropy coefficient below the critical one.
