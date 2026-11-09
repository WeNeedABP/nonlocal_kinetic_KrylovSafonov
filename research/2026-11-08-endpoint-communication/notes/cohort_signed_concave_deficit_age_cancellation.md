# Signed source-age cancellation for a concave native phase deficit

Date: 2026-11-08. Author: `/root/cohort_decoder`. Abbreviation: SAC.
Status: auxiliary signed estimate; independent audit requested.
The exact target is unresolved. This note does not identify the
observable below with the common spatial decoder or a Bayes perspective.

## 1. Exact inputs and unchanged laws

The authoritative problem is `../../../docs/research/TARGET.md`.
The following exact sources and their relevant proof sections were read:

| Input | Git blob |
|---|---|
| OEG, `../../2026-11-04-window/regularization_upper_core_ordered_envelopes.md` | `071c35ad2341df54ff0f8a12f5eabbf892149953` |
| QOC, `../../2026-11-05-native-overlap/notes/krylov_actual_own_field_source_cohort_budget.md` | `617affca3c5a2a761eb3aa143c6b5f3201bb4f9b` |
| QOC audit, `../../2026-11-05-native-overlap/audits/root_audit_own_field_source_cohort_budget.md` | `4951a4c7e9423cbf60f0be7e0b95c03b3af72a57` |
| RSC, `../../2026-11-03-window/alternative_reset_source_spatial_current_cancellation.md` | `b3e36907824075263398e3104cde262d2a70e309` |

Fix one tag and suppress its subscript. Its law is the literal OEG law,
its state is Z=(X,V), and its true validity exit is zeta. The two tags
may have different rows. Let U>=0, W>=0, q and D_n have exactly the
meanings in QOC7--11. In particular, with kappa0=2-sigma,

    (T+L)U+c0 W <= d_n,
    d_n(t,z)=C_T alpha(q(z)+b r^kappa0)+eta_n,       (SAC1)

before the true exit. The following inherited estimates will be used:

    E U(0,Z_0) <= C D_n,
    sup_(t<=T) E[1_(t<zeta) U(t,Z_t)]
                  + E integral_0^(T wedge zeta) W <= C_T D_n,
    E[q(Z_(t wedge zeta)) | F_s] <= C_T q(Z_s),
                   on {s<zeta}, s<=t<=T.            (SAC2)

The second assertion also follows directly from the full stopped
conditional version of SAC1 and the first and third. Here

    D_n=alpha(1+b r^(2-sigma))+epsilon_n+eta_n+o_n(1).

Every nonnegative native endpoint and exit allowance is retained.
Constants in SAC1--2 are independent of b,r,alpha,n in the inherited
parameter order. The initial phase laws are compact as in OEG.

Choose once a smooth even probability density g supported where
1/2<=|w|<=1. For 0<B<=1 put

    g_B(w)=B^(-d)g(w/B),
    g_B(w)<=C_g B^sigma |w|^(-d-sigma),
    kappa_B=c_* B^(-sigma).                          (SAC3)

Choose c_*>0 small enough that kappa_B g_B is below a fixed fraction
of OEG's lower stable floor. Split this independent, finite, actual
source channel from the unchanged row. Each source event is a genuine
velocity jump. This is possible for every fixed B>0, including when
its annulus intersects the constant core: a finite translation-invariant
part can be split off that additive driver and the remaining stable
lower bound stays positive. Recombining the independent streams gives
the same OEG process. The remaining finite outer acceptance rules
continue to be evaluated on its actual history.

No tilted source-count measure or uncompensated ESH history is used.
In particular no constant below contains exp(C kappa_B T). The rate
kappa_B will cancel against the normalization of every Palm sum.

## 2. A bounded concave observable and its conditional inequality

Fix a>0 and define

    Phi_a(u)=min(u/a,1),  u>=0,
    R(t,z)=Phi_a(U(t,z)).                            (SAC4)

Any nondecreasing concave function with value zero at zero and
Lipschitz constant at most 1/a could be used instead. This observable
is a function on PHASE space and is specific to the own-tag deficit.

The full stopped conditional Dynkin inequality in OEG4/QOC2 retains
the nonnegative true exit value of U. Dropping only its nonnegative
curvature integral and applying conditional Jensen give, on {s<zeta},

    E[R(t wedge zeta,Z_(t wedge zeta)) | F_s]
       <= R(s,Z_s)
          +(1/a) E[integral_s^(t wedge zeta) d_n(l,Z_l)dl | F_s].
                                                               (SAC5)

Indeed concavity gives E Phi_a(U_stop)<=Phi_a(E U_stop), monotonicity
permits use of the U inequality, and the Lipschitz bound pays its
nonnegative allowance. No nonsmooth Ito formula is being assumed.
The same inequality holds after an actual source stopping time.
If that source jump itself exits, the stopped endpoint equals its
actual postjump value and the ensuing integral is zero; the assertion
is then an equality. Thus the final exit-causing source is included.

The exact signed receiving increment at an alive old source is

    J_B(s)=E[1_(s<zeta) integral g_B(w)
                  (R(s,X_s,V_s+w)-R(s,Z_s))dw].       (SAC6)

It can have either sign. Evenness, QOC's second-difference pairing,
and Jensen imply the one-sided bound

    J_B(s) <= (C B^sigma/a)
                  E[1_(s<zeta)(W(s,Z_s)+alpha q(Z_s))].

Consequently

    integral_0^T (J_B(s))_+ ds <= C B^sigma D_n/a.     (SAC7)

For detail, the full receiving average of U is at most
U+(C_g B^sigma/2)W+C alpha B^sigma q. Jensen bounds the receiving
average of Phi_a(U) by Phi_a of that average; monotonicity and
Lipschitz continuity yield SAC7. The full original receivers and
the polynomial corrector are used. No receiver-validity truncation
is silently inserted into the even pairing.

## 3. Actual normalized cohorts and every true exit contribution

Let k(u)>=0 be a probability density on u>0 with mean at most h,
and write

    F_k(u)=integral_0^u k(v)dv,    barF_k(u)=1-F_k(u).

The OLD population's scalar observable is

    rho(t)=E[1_(t<zeta)R(t,Z_t)].

Define the alive normalized actual cohort observable

    c_k(t)=(1/kappa_B) E sum_(0<s<t, s source)
          1_(s<=zeta) k(t-s) 1_(t<zeta) R(t,Z_t).     (SAC8)

The notation s<=zeta means that the path was alive just before this
source, including a source jump that causes the exit. That event
makes no contribution to c_k but does contribute to the following
explicit nonnegative exit observable:

    x_k(t)=(1/kappa_B) E sum_(0<s<t, s source)
          1_(s<=zeta) k(t-s) 1_(zeta<=t) R(zeta,Z_zeta).
                                                               (SAC9)

Thus both a later true exit and an exit at birth are retained at
their actual postjump phase. A later source after exit is not a birth.
For each fixed native approximation and B the sums are finite almost
surely; all estimates below permit the indicated nonnegative limits.

Define also the exact, nonnegative conditional allowance

    e_k(t)=(1/(kappa_B a)) E sum_(0<s<t, s source)
          1_(s<=zeta) k(t-s)
                         integral_s^(t wedge zeta) d_n(l,Z_l)dl,
                                                               (SAC10)

where an integral starting at an already attained exit is zero.
Applying SAC5 to each actual source, taking expectations, and using
the predictable compensation formula gives

    c_k(t)+x_k(t) <= integral_0^t k(t-s)
                                      [rho(s)+J_B(s)]ds + e_k(t).
                                                               (SAC11)

In that compensation, the prebirth alive restriction is predictable.
The full postjump endpoint remains on the right, including marks
that leave the validity box. It is exactly the receiving integral
in SAC6. The source rate kappa_B cancels exactly. No acceptance
weight depending on the mark has been inserted; such a weight would
in general destroy the identical old-population baseline rho(s).

One can define a measurable slack q_k(t)>=0 as the right side of
SAC11 minus its left side. Then SAC11 becomes an equality with q_k
added on the left. This slack records the conditional Dynkin and
concavity losses. It is not asserted to be zero or independently
estimated from below.

The conditional q estimate in SAC2, the mark bound |w|<=B<=1, and
compensation show

    integral_0^T e_k(t)dt <= C_T h D_n/a.             (SAC12)

Explicitly, after a valid source birth the expected future allowance
over age u is at most

    C_T u [alpha(q(Z_s)+b r^kappa0)+eta_n].

Integration against k costs at most h. The normalized source sum of
the bracket is bounded by its prebirth time integral, since
q(x,v+w)<=C q(x,v) for |w|<=1. The initial compactness and SAC2
bound this integral by C D_n, uniformly in B and kappa_B. Exit at
birth gives no future allowance. This proves SAC12 without any
source-count moment estimate.

## 4. Exact signed balance and the two age faces

Integrating the equality version of SAC11 and changing the order
of integration gives the exact signed relation

    integral_0^T [c_k+x_k-rho]dt
      = -integral_0^T barF_k(T-s)rho(s)ds
        +integral_0^T F_k(T-s)J_B(s)ds
        +integral_0^T e_k(t)dt-integral_0^T q_k(t)dt.  (SAC13)

The old deficit is NOT estimated twice and then divided by h.
Its age convolution cancels in the time interior. The displayed
terminal age face is what remains for an unseeded cohort.

For the usual seed, put

    c_k^seed(t)=c_k(t)+barF_k(t)rho(t).                (SAC14)

The seed is the actual old path with the deterministic tail weight,
not an extra initial phase law. Without killing its expected total
normalized population is one. For exponential ages this is the
standard shot-noise seed e^(-t/h), with jumps 1/(kappa_B h).
The exact seeded relation is

    integral_0^T [c_k^seed+x_k-rho]dt
      =  integral_0^T barF_k(t)rho(t)dt
        -integral_0^T barF_k(T-s)rho(s)ds
        +integral_0^T F_k(T-s)J_B(s)ds
        +integral_0^T e_k(t)dt-integral_0^T q_k(t)dt.  (SAC15)

Both age faces are retained, with their actual signs. The exit
observable is also retained on the left. The seed is an alive
old-population term, so no unrecorded seed exit value is used in
this identity. If the population is interpreted with a stopped
seed instead, its extra exit value must be added on both sides.

By SAC2 and R<=U/a,

    sup_t rho(t)<=C_T D_n/a,
    integral_0^T barF_k(t)rho(t)dt<=C_T h D_n/a,

because integral_0^infinity barF_k equals the mean age. Dropping
only the nonnegative terminal face, q_k, and x_k now yields

    integral_0^T [c_k^seed(t)-rho(t)]dt
                             <= C_T (B^sigma+h) D_n/a. (SAC16)

This is a ONE-SIDED bound on a signed time integral. It does not
bound its absolute value, the integral of the positive part of the
pointwise difference, or the variation of either population.

If B^sigma<=h, division of SAC16 by h gives

    (1/h) integral_0^T [c_k^seed-rho]dt <= C_T D_n/a.  (SAC17)

There is no factor 1/h multiplying an old fidelity estimate on the
right. The compensated signed quantity is essential to that fact.

## 5. Time tests and exact interior cancellation

For a nonnegative C1 time function psi define

    K_T^*psi(s)=integral_0^(T-s) k(u)psi(s+u)du.

The unseeded exact identity becomes

    integral psi(c_k+x_k-rho)
      = integral (K_T^*psi-psi)rho
        +integral (K_T^*psi)J_B
        +integral psi e_k-integral psi q_k.          (SAC18)

All integrals here run from 0 to T. Its old-population term splits
exactly as

    (K_T^*psi(s)-psi(s))rho(s)
      = -psi(s)barF_k(T-s)rho(s)
        +rho(s) integral_0^(T-s)
                            k(u)[psi(s+u)-psi(s)]du. (SAC19)

Seeding adds integral psi(t)barF_k(t)rho(t)dt. The first term in
SAC19 is the terminal face, and the second is the interior
time-translation term, bounded in absolute value after integration
by C_T h ||psi'||_infinity D_n/a. Consequently

    integral psi(c_k^seed-rho)
       <= C_T [(B^sigma+h)||psi||_infinity
                             +h||psi'||_infinity] D_n/a. (SAC20)

This is an actual-source signed time-test estimate. It makes no
claim that a spatially dependent test can be inserted without
retaining its transport current and the associated defect terms.

## 6. Native parameters and the remaining communication interface

Take a to be a fixed positive multiple of the sharp OEG gap
Delta_(alpha,b), not of the unnormalized field amplitude. At each
fixed b,r,B,h,a/Delta and age density, first take the native-index
limit and then the small-exponent limit. Since

    Delta_(alpha,b)/alpha -> D_(b,T) comparable to log b,

SAC17 gives, when B^sigma<=h,

    limsup (1/h) integral_0^T [c_k^seed-rho]dt
                <= C_T (1+b r^(2-sigma))/D_(b,T).    (SAC21)

For r=b^(-a0), a0>1/(2-sigma), this upper bound tends to zero.
The scale B and mean age h may depend on b before those native
limits, and kappa_B=c_* B^(-sigma) may diverge. The proof constants
are uniform in that rate. No ESH uncompensated exponential factor
has been hidden. At fixed preceding parameters, division by the
positive gap and by h is taken only after the native error has
been sent to zero in the stated order.

This genuinely cancels the old baseline for the concave PHASE
observable R. It does not imply the same cancellation for the
common spatial decoder A(t,x): pointwise upper bounds of decoder
errors by phase proxies do not compare two signed differences.
Nor is a tag-dependent phase proxy automatically the fitted Bayes
profile of the old or cohort spatial populations.

The inherited reset-current calculation RSC retains a nonnegative
spatial-copy information term and its four rectangle faces. SAC
does not remove that term by replacing its Bayes perspective with
Phi_a(U); the required identification has not been proved. It
also supplies no affine velocity carrier, common inter-tag
occupation component, or new regularity conclusion for the target.

The concrete next step is to derive an actual spatially tested
source/transport identity whose information or decoder functional
has this same signed baseline cancellation, while retaining the
old and cohort populations and all transport, exit, and copy terms.
