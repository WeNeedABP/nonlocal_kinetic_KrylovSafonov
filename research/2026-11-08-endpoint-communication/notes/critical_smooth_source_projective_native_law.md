# A critical smooth source on a projective native law

Date: 2026-11-09 UTC. Author: /root/scalar_endpoint.
Abbreviation: CSP.
Status: **proved auxiliary actual-law construction and finite-floor source
ledger; independent audit requested.** The remaining coefficient and spatial
currents are not bounded here.

VSC constructs an infinite added smooth-source clock with a finite quadratic
likelihood clock. The finite quadratic clock is needed there for terminal
equivalence and comparison with the older law. It is not needed when the
objective is one new native law with the same structural row bounds. This
note takes the smooth-source amplification constant at small remaining
time. It obtains a genuinely critical rate proportional to 1/tau, while
the positive information debit stays integrable.

The construction preserves the original continuous sharp field, its
initial tagged law, the actual complete predictable row, and every full
receiving tail. It does not replace the physical process by its smooth
birth distribution.

## CSP1. Parameters and the complete row

Use the original actual TSC law, its immutable initial tag I, and its
predictable even multiplier k. Write

    nu(dw)=|w|^(-d-sigma)dw,
    lambda_* <= k <= Lambda_*,
    0<sigma<2.                                           (CSP1)

The TSC decreasing raw-field source has a strict curvature margin.
The SCS added-row bound lambda_* nu/2 consumes at most half that
margin. Retain the original continuous U_alpha and its clipped field
F_alpha; all statements about their budgets use this same field.

Use the finite-moment Student SCS density

    p_H(w)=c H^(-d)(1+|w|^2/H^2)^(-(d+sigma+2)/2).         (CSP2)

The stable SCS density also suffices for the construction and the source
ledger; CSP2 specifies one choice and will be useful for later changing-
parameter tests. Fix beta>0, omega_0 in (0,1], and

    p>1/(2-sigma).

Let chi be continuous, equal to one on [0,1/2] and zero on [1,infinity).
For 0<r<1 put

    ell(r)=log(e/r),
    H(r)=(beta r)^(1/sigma),
    B(r)=B_0 ell(r)^p,
    R(r)=H(r)/B(r),
    f(r)=c_f lambda_* H(r)^(-sigma)=c_*/(beta r),
    omega(r)=omega_0 chi(r).                             (CSP3)

Extend H, B and f constantly for r>=1 and set omega=0 there.
The constants c_f small and B_0 large are fixed as in SCS, independently
of alpha, r, and beta. The scaling makes these choices uniform in beta.

At each actual incoming history solve the SCS contraction

    q_r=k+omega(r) h_r[q_r]/nu,
    h_r[q]=f(r)p_(H(r))-L_(q,<=R(r))p_(H(r)).             (CSP4)

The ratio notation in CSP4 is the multiplier of the even source density.
The operator in h_r uses the actual incoming multiplier q_r as a
function of its jump mark. It is not a transposed or conditional future
row. The SCS proof gives, pointwise at that incoming history,

    h_r[q_r]>=0,                  int h_r[q_r](w)dw=f(r),
    h_r[q_r]<=lambda_* nu/2,
    lambda_*<=q_r<=Lambda_*+lambda_*/2,                   (CSP5)

and

    (1-delta(r))f(r)p_(H(r)) <= h_r[q_r]
                            <= (1+delta(r))f(r)p_(H(r)),
    delta(r)<=delta_0 ell(r)^(-a),
    a=p(2-sigma)>1,              0<delta_0<=1/2.          (CSP6)

Here

    kappa(r)=f(r)delta(r)
       <= C Lambda_* R(r)^(2-sigma)H(r)^(-2)
       <= c_* delta_0/[beta r ell(r)^a].                 (CSP7)

Increasing the harmless upper bound for delta within CSP6 is allowed
when needed to use the displayed same kappa in the source inequalities.
All estimates hold for the complete row in CSP4, not merely for k.

The total added rate and its quadratic likelihood clock are infinite:

    int_0^(1/2) omega(r)f(r)dr=infinity,
    int_0^(1/2) omega(r)^2 f(r)dr=infinity.               (CSP8)

The positive information clock is finite:

    K:=int_0^1 omega(r)kappa(r)dr
       <=c_* omega_0 delta_0/[beta(a-1)]<infinity.        (CSP9)

The factor 1/[beta(a-1)] is retained. Beta is fixed before the
alpha->0 limit. No uniformity as beta->0, sigma->2, or a->1 is asserted
for K. The native structural row bounds in CSP5 are uniform in beta.

## CSP2. Consistent finite-prefix laws

Fix a total diagonal time L in [2,3]. At physical time s<L use
h_(L-s)[q_(L-s)]. It is a true subchannel of the OLD TSC row, since
CSP5 gives h<=lambda_* nu/2<=k nu. Mark its actual jumps by independent
uniform thinning of the old jump measure. Its count N^L has deterministic
compensator

    f(L-s)ds                                             (CSP10)

in the filtration retaining the tag and all physical history.
For every t<L the compensator on [0,t] is finite. Define

    W_t^L=Ecal(int_0^. omega(L-s)
                    [dN_s^L-f(L-s)ds])_t.                (CSP11)

The usual localized square calculation, with its finite deterministic
clock, gives

    E[(W_t^L)^2]
       =exp(int_0^t omega(L-s)^2 f(L-s)ds)<infinity.       (CSP12)

The equality and E W_t^L=1 also hold conditionally on either initial
tag. Thus W_t^L defines a genuine probability measure Q_t^L on the
entire earlier history, preserving the initial tagged law. For
0<=s<=t<L, the martingale property gives

    Q_t^L restricted to F_s = Q_s^L.                     (CSP13)

Consequently the finite-prefix laws are exactly consistent. They are
not merely a tight family of laws with unrelated earlier paths.

Under every Q_t^L the complete physical jump row up to t is q_(L-s).
Indeed the h flag's intensity becomes (1+omega)h, so the added channel
has intensity omega h. Conditional thinning of the flagged events with
probability omega/(1+omega) realizes that added channel on the same
physical path. Both h and the added row are even; their compensated
first moment is zero. The kinetic identity dX=V ds is unchanged.

## CSP3. An actual law up to and including the terminal time

The consistency in CSP13 defines Q^L on the canonical path space over
[0,L), retaining I, the phase path, the source marks, and the predictable
control/source variables needed by TSC. One may use countably many
prefixes increasing to L. No assertion about the original measure's
terminal density is involved.

Here is also a measurable construction of the L family sufficient for
every averaged diagonal formula below. Work on [2,3] times the original
marked probability space. The source thinning can be chosen jointly
measurable in L: its density is jointly measurable because the SCS
fixed point is the limit of its measurable contraction iterates. For
each n use the rescaled prefix 0<=s/L<=1-2^(-n), with density
W_(L(1-2^(-n)))^L. These probability kernels are measurable in L and
consistent on their common prefix sigma-fields. Their projective
extension is a probability on L and paths on the open rescaled interval.
Disintegration supplies a measurable family Q^L for almost every L.
The initial tag masses are unchanged conditionally on L.

All formulas integrated in L therefore refer to this one measurable
family. The same standard Borel extension can be made for each fixed
L separately. Continuity of the old row in state or of Q^L in L is
not required.

The new path has a genuine terminal phase limit. On [0,L) its full
jump row satisfies CSP5. Jumps |w|>1 have a finite compensator on this
finite interval, hence only finitely many occur almost surely. Its
compensated small-jump martingale has

    E int_0^L int_(|w|<=1) |w|^2 q_(L-s)(w)nu(dw)ds
                       <= C L < infinity.               (CSP14)

It is an L2-bounded martingale, and therefore converges at L. The
velocity truncation drift is zero by evenness, and there is no continuous
velocity covariance. Thus V_(L-) is finite almost surely. Defining

    V_L=V_(L-),        X_L=X_0+int_0^L V_s ds              (CSP15)

extends the physical path to [0,L]. The infinitely many source flags
near L are allowed; they are not finitely many large physical jumps.
The usual bounded-test martingale identities pass to L by localization,
CSP14, and the full stable tail bound. No jump is artificially placed
at the deterministic terminal time.

This is the same elementary bounded-characteristic terminal-extension
mechanism used in FTS4; only that mechanism is imported. No singular
occupation or transition statement from FTS is used.

For clarity, the marked terminal law generally has NO terminal density
W_L^L relative to the old law. Where omega=omega_0, set

    F_t=int f(L-s)ds

over that final segment. F_t tends to infinity. The compensated counting
martingale strong law gives N_t/F_t->1 under the old law, and therefore

    log W_t^L/F_t -> log(1+omega_0)-omega_0 <0.            (CSP16)

So W_t^L->0 old-law almost surely. Under the new law the same flag has
intensity (1+omega_0)f, and N_t/F_t->1+omega_0. These incompatible
limits show singularity of the marked terminal laws. This statement
does not assert singularity of their unmarked phase projections.
There is no contradiction with E W_t^L=1 for every t<L: this
martingale is not uniformly integrable.

## CSP4. Direct native budgets on the new terminal law

On every strict prefix the SCS/TSC product rule is exact. If

    Y_t=I+(1-2I)U_alpha(t,Z_t)=Y_0+N_t-A_t

is the original TSC decomposition, then under Q^L the added drift is

    (1-2I) omega(L-t)/2
             int delta_w^2 U_alpha(t,Z_t) h_(L-t)(w)dw.  (CSP17)

The domination h<=lambda_* nu/2 and the original strict TSC curvature
margin show that subtracting this signed added drift from A leaves
a continuous increasing compensator, still dominating a fixed positive
multiple of the full absolute-curvature clock. The possible additional
decreasing drift in the TSC limit remains present.

The deterministic range envelope of U_alpha and the maximal stable
phase moments apply directly under CSP5. They are not transported by
a terminal likelihood. The same optional-sampling, Tanaka, and bracket
arguments as TSC/AHB therefore give, uniformly in the prefix t<L,

    sup_t E_(Q^L)|F_alpha(t,Z_t)-I| <= C D_alpha(3),
    E_(Q^L) int_0^t int |delta_w^2 U_alpha|nu(dw)ds
                                            <= C D_alpha(3),       (CSP18)

together with the AHB all-horizon decreasing-source, full clipped
jump-energy, and clipped-variation bounds. In the present native
normalization D_alpha(3)=O(alpha).

The terminal phase limit, continuity of the fixed-alpha U_alpha, and
the same spare maximal phase moments pass these estimates to L.
For the positive curvature and source clocks use monotone convergence;
for the field and its range envelope use uniform integrability.
In particular the terminal value is the value of the SAME original
field at (L,Z_L). The total source and its L2 bound also pass by the
prefix bounds. These facts justify the full clipped terminal bracket
and variation arguments; they are not obtained from terminal
equivalence with the old law.

## CSP5. The exact critical source/refit identity at positive copy time

At (t,tau), use the physical law Q^L with L=t+tau and its ordinary
joint future-copy observation. Write rho_i for the colored copied
densities, rho=rho_0+rho_1, b=rho_1/rho, and

    r_I=Risk(rho)=int rho b(1-b).
    P_i=rho_i *_v p_(H(tau)),
    r_P=Risk(P),           Delta=r_P-r_I>=0.              (CSP19)

Let G be the normalized TRUE h_tau birth from this SAME physical
incoming population, observed with the same future copy. Its tag
masses equal those of rho because int h_tau=f(tau) is deterministic,
including conditional on the actual history and tag. CSP6 implies

    (1-delta(tau))P_i<=G_i<=(1+delta(tau))P_i.             (CSP20)

Let beta_G=G_1/G and R_G=int G(b-beta_G)^2. The actual added source
is omega f(G-rho), and its exact contribution to the information
E(rho)=int rho b^2 is

    S=omega f[r_I-Err_G(b)].                             (CSP21)

Since Err_G(b)=Risk(G)+R_G and
Risk(G)>=(1-delta)Risk(P), one obtains

    S<=omega kappa r_I
       -omega(f-kappa)Delta-omega f R_G.                 (CSP22)

For tau<=1/2 the two negative coefficients satisfy

    omega(f-kappa)>=omega_0 c_*/(2 beta tau),
    omega f=omega_0 c_*/(beta tau).                      (CSP23)

Thus the TRUE receiving-refit and additive-observation risk-gap
penalties have a critical 1/tau clock. Their coefficients may be
made arbitrarily large by taking beta small, while the structural
row interval in CSP5 stays fixed. The accompanying finite K in
CSP9 grows with beta^(-1), so this is a fixed-parameter choice before
alpha tends to zero, not a uniform free constant.

Let T_k denote the full copied residual current of the ORIGINAL
incoming row k under the NEW physical law. Let T_q be that of the
COMPLETE row q. At every positive floor,

    D E(rho)=T_k+S=T_q,        D=partial_t-partial_tau.   (CSP24)

The added source is not added again to T_q. All large and small
original jumps remain inside these currents.

In coordinates (t,L), D is the physical derivative at fixed L.
The entire earlier protocol s->(H(L-s),R(L-s),omega(L-s)) is fixed
under this differentiation. There is no derivative of an earlier
likelihood or an omitted population-replacement face. Conversely,
differentiating the auxiliary observation P with H=H(tau) DOES
create its changing-H term. CSP24 does not discard that term.

## CSP6. Native coarse/fine faces and the finite-floor pressure

For tau=1, all earlier physical times have remaining horizon at least
one, so omega=0 throughout that past. The actual coarse population at
physical time L-1 is exactly the old TSC population. Its usual fixed
unit-copy risk satisfies

    r_I(L-1,1)>=c>0,        L in [2,3],                 (CSP25)

with a structural c. For example, unchanged positive tag masses and
the uniform phase moment put positive mass of both tags in a fixed
ball; positivity of the unit joint-copy density then gives the claim.

For each fixed alpha and almost every L, the terminal path limit and
vanishing copy imply

    F_alpha(L-tau, Z_(L-tau)+copy_tau)
                         -> F_alpha(L,Z_L)

in probability under the joint Q^L/copy law. The field is continuous
for this FIXED alpha and is clipped in [0,1]. It is therefore a valid
bounded predictor of the tag. CSP18 and dominated convergence yield

    limsup_(tau->0) int_2^3 r_I(L-tau,tau)dL
                                      <= C D_alpha(3). (CSP26)

This proof requires no comparison of Q^L with Q^(L') and no terminal
old-law density. The measurable family from CSP3 is sufficient.
The real fine physical strip is [2-tau,3-tau]; it is never moved
back to an earlier launch strip.

Along a fixed L, d_tau r_I=T_q. Hence, for every eta>0 and
0<tau_0<1, the exact integrated identity is

    int_2^3 int_(tau_0)^1 T_q/(r_I+eta)d tau dL
       =int_2^3 log[(r_I(L-1,1)+eta)/
                    (r_I(L-tau_0,tau_0)+eta)]dL.        (CSP27)

All quantities refer to their own physical time L-tau. With
eta=alpha^theta, 0<theta<1, choose the positive floor tau_0(alpha)
after fixing alpha by CSP26. Jensen's inequality on the fine face
and CSP25 give

    int int T_q/(r_I+alpha^theta)
                         >=theta log(1/alpha)-C.         (CSP28)

CSP22 sharpens the ORIGINAL-row version to

    int int T_k/(r_I+eta)
       >= int log[(r_coarse+eta)/(r_fine+eta)]dL - K
          +int int omega(f-kappa)Delta/(r_I+eta)
          +int int omega f R_G/(r_I+eta).                (CSP29)

The two last terms are nonnegative. The positive source term costs
at most K, since r_I/(r_I+eta)<=1. Formulas CSP27--29 are first used
at positive floors. No separate convergence of the positive and
negative parts of T_k or T_q at tau=0 is asserted. If a nonnegative
refit integral diverges as the floor falls, CSP29 has its corresponding
extended lower-bound meaning.

This is a diagonal identity with its actual coarse and fine moving
faces. A rectangular rewriting must additionally retain the two
physical-time faces. The terminal lack of equivalence means the
VSC/MQC signed four-face comparison with the OLD law is not available.
No such comparison is used in CSP27--29.

## CSP7. Scope and the next mathematical obligation

The construction replaces VSC's subcritical amplification by a
critical, arbitrarily strong fixed coefficient of 1/tau. It pays a
TRUE receiving-refit and a same-prior smoothing gap with only a finite
positive logarithmic source debit. It retains all native field,
source, and full-tail budgets under one actual terminal law for
each diagonal.

It supplies no upper bound for the remaining original-row copied
current T_k, no positive-age score propagation, and no spatial
transport covariance estimate. The generic smoothed-current bound
with H(tau)^sigma=beta tau still has order 1/tau. It cannot merely
be integrated and declared finite. A combined entropy using the
critical penalties must keep its changing-H derivative, true
post-source second observation, physical-time faces, and original
current. Establishing that signed bound remains an open obligation.

Frozen sources:

- VSC, variable_smooth_complement_finite_positive_clock.md,
  a17ac2810883eba6b28662007a690e74e66a2593.
- SCS, positive_smoothed_core_complement_source.md,
  176e26ec590b4dd831d8177e4dd8cd16b7e81a69.
- STP, student_smoothing_temporal_log_gap_and_native_faces.md,
  4e9be74162b202664b30ab3cc0cda9405ffb64a2.
- MAS, multiplicative_aligned_segment_source_and_selfconsistent_row.md,
  52b04ca379551a62d9a52c362027edb4f80258ac.
- TSC, ../2026-10-29-window/binary_two_sided_sign_curvature_reduction.md,
  1e1aabb824239c92006303a1ae982093520012d7.
- AHB, all-horizon native source/curvature ledger,
  1f03dfed40ed048469ae409ca9921d6bc36be82c.
- FTS4, ../2026-11-03-evening/comm_focal_terminal_spatial_singularity.md,
  cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a, only its bounded-
  characteristic terminal-extension argument.

