# Independent audit of the stationary mark telescope and endpoint loss

Date: 2026-11-13 UTC. Reviewer: /root/native_communication.

CANDIDATE_VERSIONS:
- SMT v1, notes/actual_stationary_multiscale_mark_telescope_obstruction.md,
  Git blob d89d9d3fd760f6ad426570d90a2baad3838e5df0.
- NMV v1, notes/normalized_mark_variation_and_endpoint_power_loss.md,
  Git blob 09c6659a22f59bfaf88c10f4c50cfc36f7cff251.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction of both
complete exact blobs. The reviewer did not author either source.
All calculations below were independently reconstructed from the stated
definitions. This is written scrutiny, not formal verification.

VERDICT: NO_GAP_FOUND in the stated auxiliary and method-obstruction scope.

SCOPE_CHECKED: SMT's explicit full-line process, projected stationarity,
genuine-copy coefficient posterior and failure of the displayed telescope;
NMV's normalized measure variation, sharp Volterra bound, radial covariance
identity and Taylor decomposition.

NOT_CHECKED: NPD's separate physical-current inequality, the unrestricted
target-to-native reduction, a general stable occupation theorem, or GAC8.
Neither audited source claims those conclusions.

## 1. SMT constructs one fixed structural class

The two nonnegative bumps have disjoint supports strictly inside (1,2).
Their integrals against (1-cos u)|u|^(-1-sigma) are strictly positive.
The displayed ratio therefore makes the even, nonzero chi obey

    int chi(u)(1-cos u)|u|^(-1-sigma)du=0.

Normalizing by its nonzero sup norm preserves this identity.
For k_n=4^n, the supports 1/k_n<|w|<2/k_n are disjoint.
Thus q_N lies in [a0-b,a0+b] with fixed bounds independent of N.

The proposed realization is literal. The homogeneous part
(a0-b 1_(A_N))nu is a nonnegative symmetric Levy measure.
The added density on one occupied annulus is
b[1+chi(k_nw)cos(k_nv)]nu, which is nonnegative and bounded.
The union contains finitely many annuli bounded away from zero for
each fixed N, so its proposal rate is finite. Interlacing gives
a conservative full-line process without an unstated rough-law
existence theorem. Infinite small homogeneous activity and all
large tails remain.

## 2. Projected stationarity is justified, with its precise scope

On normalized Haar measure of the circle, the forward action is

    int [q_N(v-w,w)-q_N(v,w)]nu(dw).

Expanding cos(k_n(v-w)), the sine contribution integrates to zero
because chi(k_nw) and nu are even. The cosine contribution is

    b cos(k_nv) k_n^sigma
       int chi(u)(cos u-1)|u|^(-1-sigma)du=0.

This finite-annulus computation is absolutely integrable.
The homogeneous generator annihilates Haar measure. The finite
bounded perturbation of the homogeneous circle semigroup therefore
preserves Haar exactly.

The full-line V starts uniformly on [0,2pi), so its residue is
stationary Haar. X0 is independently uniform on that interval.
Because q_N depends on v only, the entire velocity history is
independent of X0. Conditional on that history,

    Y_s=X0+int_0^s V_u du-sV_s

is X0 plus a fixed shift. Its residue is uniform and independent
of the history. Therefore (Y_s mod 2pi,V_s mod 2pi) is product Haar.

This is an actual product-started full-line kinetic law observed
modulo 2pi. It does not assert stationarity or absolute-density
bounds for the unprojected full-line phase law. Càdlàg velocity
paths are bounded on each finite compact time interval pathwise,
so their time integrals exist even when a first moment is absent.

## 3. The copy is genuine and the posterior is explicit

The independent future copy is specified by its velocity exponent
theta c_sigma r |k|^sigma. Incoming Y is Haar and independent,
so observing the copied spatial coordinate gives no extra
information about the copied velocity noise. Correlation between
the two noise coordinates therefore does not alter the coefficient
posterior.

The coefficient mode cos(k_n V_s) has conditional expectation

    exp(-theta c_sigma r k_n^sigma) cos(k_n v_out).

Only the Fourier mode (0,k_n) is involved. This proves SMT8 for the
real kinetic future copy; no independent spatial replacement is used.

The output density with respect to product Haar is one.
At a fixed w at most one annular mode is present. Its square
integrates to a0^2 plus half its squared amplitude. Thus the stated
coefficient potential is exactly SMT9. In the annular mark integral,
put u=k_nw and h=r k_n^sigma; this gives precisely SMT10.

The baseline constant a0^2 cancels between the two amplitudes.
All remaining terms of the amplitude difference are nonnegative.

## 4. Linear accumulation does refute the displayed normalized telescope

The mark measure is a probability:
after w=r^(1/sigma)u its total integral is J_sigma/J_sigma=1.

For each mode n, the physical copy-scale interval
[k_n^(-sigma),2k_n^(-sigma)] lies inside
[epsilon_N,R_*], with epsilon_N=k_N^(-sigma) and
R_*=2k_1^(-sigma). On that interval, substitution h=r k_n^sigma
gives the same positive constant c_* from SMT11.

These intervals need not be disjoint. The argument restricts
a DIFFERENT nonnegative summand to its own interval and applies
Tonelli; overlapping intervals cause no double-counting error.
Their sum yields c_* N.

Meanwhile every observed conditional coefficient remains between
a0-b and a0+b. Integrating its square against a probability mark
measure gives V_(epsilon_N)^theta0<=(a0+b)^2.
No constant independent of N can satisfy SMT3.

The observed physical power density is identically one, hence its
physical current is zero. The growing positive coefficient square
is an overestimate on this example. This is why SMT does not
refute the signed physical current or GAC8, and why it is not a
two-color/native counterexample. The constant compatible classical
field f=0 contributes no nontrivial coarse risk.

## 5. NMV's exact 2-sigma normalization debit

In dimension d, radial integration gives

    J_sigma=|S^(d-1)|[1/(2-sigma)+1/sigma].

The small-radius mass is sigma/2 and the large-radius mass is
(2-sigma)/2. On the small branch the logarithmic derivative of the
density factor is 1-2/sigma; on the large branch it is 1.
The two density formulas agree at |w|=r^(1/sigma), so
differentiating the moving division produces no boundary atom.

Hence the negative mass is

    (2/sigma-1)(sigma/2)=(2-sigma)/2,

equal to the positive mass. The full variation is 2-sigma.
For a bounded V, subtract its infimum and compare the positive
and negative parts. This yields

    |int V partial_(log r)m_r|
       <=((2-sigma)/2)osc V.

This is the stated exact factor, rather than twice that factor.
Its size tends to zero near sigma=2, but integration over an
unbounded logarithmic interval is still divergent for fixed
sigma<2 unless additional cancellation is proved.

## 6. The Volterra conclusion is sharp

Set x=log(T/epsilon), F(x)=E(T exp(-x)) and

    G(x)=C0+a int_0^x F(y)dy.

Local integrability of E away from zero makes G locally absolutely
continuous. The hypothesis gives F<=G and G'<=aG almost everywhere.
Thus G<=C0 exp(ax), and the same bound holds for F at every point
where the stated hypothesis is imposed.

For a>0, E(epsilon)=C0(T/epsilon)^a gives equality because

    a int_epsilon^T C0(T/r)^a dr/r
       =C0[(T/epsilon)^a-1].

The a=0 case is simply E<=C0. Consequently choosing a small but
fixed positive a cannot prove a uniform endpoint bound.
Allowing gamma to vary with epsilon does not produce an L^gamma
bound at any fixed gamma>1.

For the displayed rectangle,
Tonelli changes the region
0<=s<=T-epsilon, epsilon<=r<=T-s
to epsilon<=r<=T, 0<=s<=T-r.
Its residual is exactly a int_epsilon^T E(r)dr/r, with the
defined fine-edge E(r). It is not a bounded-norm positive
operator uniformly as epsilon tends to zero.

This sharp scalar example is not asserted to be the physical
power energy of the SMT law, whose energy is constant.

## 7. Radial covariance and complete Taylor terms

Write a=2-sigma and
M_z(r)=int omega tensor omega k(z,r omega)domega.
Then

    A_rho=a rho^(-a) int_0^rho r^(a-1)M_z(r)dr.

The fundamental theorem for locally integrable radial functions
gives, almost everywhere in rho,

    partial_(log rho)A_rho=a[M_z(rho)-A_rho].

The ellipticity matrix bounds follow by integrating
omega tensor omega over the sphere. This proves NMV6--7 without
differentiating any measurable physical-time coefficient.

For k(w)=a0+b cos(omega log|w|), integrating the complex power
r^(a+i omega-1) gives the displayed factor a/(a+i omega).
At omega=a the covariance oscillation has amplitude b/sqrt(2)
times the sphere factor, and its logarithmic derivative has
amplitude ab/sqrt(2). Its absolute variation therefore grows
linearly in the logarithmic interval length.

Finally

    int_(|w|<rho) w tensor w k nu
       =rho^(2-sigma)A_rho/(2-sigma),

so the leading generator term has the exact factor
rho^(2-sigma)/(2(2-sigma)). The centered Taylor remainder and
the entire |w|>=rho tail are retained in NMV9.
The full tail is bounded by C Lambda ||f||_infinity rho^(-sigma).
A Holder modulus of D_v^2 f of exponent eta gives the radial
remainder rho^(2+eta-sigma)/(2+eta-sigma), with its stated
seminorm. Multiplication by 2-sigma gives that factor on the
tail, but does not remove the terms at fixed sigma<2.

## Conclusion and fragile interface

The two exact notes establish the failure of one positive,
scale-normalized mark-energy telescope and identify its genuine
logarithmic endpoint debit. They do not establish failure of a
signed row-aggregated estimate, of all density arguments, or of
the original Holder target.

MOST_FRAGILE_STEP_RECONSTRUCTED: projected stationarity, the
genuine-copy posterior, and the changing probability mark weight
were kept separate. The true physical power current vanishes,
while the changing weight selects different positive annular
defects. This is the correct scope of the obstruction.

No external regularity theorem or numerical experiment was
needed. The exact audit is saved as an immutable repository blob
during the executor outage.
