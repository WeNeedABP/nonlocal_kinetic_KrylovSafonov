# Positive tent mark averaging on the unchanged actual law

Date: 2026-11-17 UTC. Author: `/root/material_time`, with `/root`
specifying the full-shell endpoint convention and positive-channel use.
Identifier: **PTP28**, version 2.
Status: proposed complete auxiliary construction; independent audit requested.
The exact target and the integrated common-current obligation remain open.

This gives JOP28's second-order observed-generator error with an explicit
partition into POSITIVE even mark features. It uses the Cartesian hats
already present in BMA, but forms a reversible averaging of the row on
the SAME stable mark space. The original law is unchanged, the original
ellipticity interval is preserved, and its literal signed residual is
retained. Boundary tents contribute only an integrated second-order error.

## 1. Statement and declared observation family

Let nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2. Let q(zeta,w) be an arbitrary
measurable latent row with

    lambda<=q(zeta,w)=q(zeta,-w)<=Lambda.

For a finite positive latent measure mu, physical coordinate Z in R^n,
positive Gaussian covariance C, and L:R^d->R^n, put

    J_w f(y)=[f(y+Lw)+f(y-Lw)-2f(y)]/2,
    kappa=||C^(-1/2)L||,
    A^q mu(y)=int mu(dzeta)int q(zeta,w)J_w p_C(y-Z)nu(dw).

Fix 0<kappa_0<=kappa_1<infinity, a family with kappa in that interval,
an integer N>=2, and 0<tau<=1/8. There are finitely many fixed mark
features c_l(w), chosen before the prior and before a member of the
observation family is selected, and latent coefficients b_l(zeta), with

    c_l>=0,       c_l(w)=c_l(-w),       sum_l c_l(w)=1,
    lambda<=b_l(zeta)<=Lambda,
    q_N(zeta,w)=sum_l b_l(zeta)c_l(w),                    (PTP1)

such that, with M the feature count,

    ||A^q mu-A^(q_N) mu||_1
       <=C Lambda mass(mu) kappa^sigma [tau+N^(-sigma)], (PTP2)
    M<=1+C J N^d,
    R_H(q_N)<=Lambda sqrt(M),                            (PTP3)
    J<=C_(d,sigma)[1+log(kappa_1/kappa_0)+log(1/tau)].    (PTP4)

Constants may depend on fixed d,sigma and Gaussian normalization.
The zero map L, excluded only from the displayed positive kappa range,
has identically zero observed jump action and is separately trivial.

The phrase finite positive channels means a finite FAMILY of positive
Levy measures c_l nu. Every nonconstant-label channel below has finite
activity on a bounded annulus. The complementary constant-label channel
retains the entire small-mark region and can have infinite activity.

## 2. Full shells and the reversible tent operator

Take

    r=tau^(1/(2-sigma))/kappa_1,
    R=tau^(-1/sigma)/kappa_0.

Let J be the least positive integer with R_*:=2^J r>=R. Then
R<=R_*<2R. Use the FULL dyadic shells

    Omega_j={a_j<|w|<2a_j},    a_j=2^j r,
    j=0,...,J-1.                                         (PTP5)

The finitely many spherical boundaries have nu-measure zero and are
assigned to the complementary feature. This symmetric convention has
no effect on any integral. Full shells avoid a thin final shell whose
boundary layer could occupy most of its normalized stable mass.

On one shell Omega={a<|w|<2a}, choose h=a/(K_d N), where the fixed
K_d is large enough that 4 sqrt(d) h<=a/4 for N>=2. For lattice
centers z_j=h j, j in Z^d, use the product tents

    phi_j(w)=product_(k=1)^d (1-|w_k/h-j_k|)_+.

The exact whole-space identities are

    sum_j phi_j(w)=1,     sum_j phi_j(w) z_j=w,
    phi_(-j)(-w)=phi_j(w).                                (PTP6)

Only indices with

    m_j=int_Omega phi_j(w)nu(dw)>0

are retained. There are at most C_d N^d of them. At every interior
point of Omega, omitting zero-mass tents changes neither identity in
PTP6. Define

    S f(w)=sum_j phi_j(w) [int_Omega phi_j(u)f(u)nu(du)]/m_j,
                 w in Omega.                             (PTP7)

Its kernel is the symmetric nonnegative finite sum
`sum_j phi_j(w)phi_j(u)/m_j`. Thus S is positive, preserves constants
and nu on Omega, is self-adjoint for nu, and contracts L1 and L2.
No denominator lower bound for a barely intersecting boundary tent
is needed for any of these facts.

Set

    beta_j(zeta)=[int_Omega phi_j(u)q(zeta,u)nu(du)]/m_j.

Then beta_j lies in [lambda,Lambda]. Symmetry of Omega, nu and q
gives beta_(-j)=beta_j. The averaged row S q can therefore be written
using reflected pairs as

    S q(w)=sum_[j] beta_j(zeta) [phi_j(w)+phi_(-j)(w)],   (PTP8)

with a singleton convention for a self-reflected index if needed.
The paired features are positive and even and sum to one on the shell.
The Taylor estimate below uses the UNPAIRED local operator PTP7;
pairing its coefficient representation afterward does not introduce
a long displacement between opposite parts of the shell.

On all shells use PTP8; on their complement set q_N=lambda. The
complement indicator is c_0 with b_0=lambda. This gives PTP1 exactly,
including on the assigned null boundaries. Measurability of beta_j
follows from its defining finite integral. Predictable dependence of
the original row is also preserved.

## 3. Stable-density centroid bias and the boundary strip

Let

    z_j^nu=[int_Omega u phi_j(u)nu(du)]/m_j.

For EVERY retained tent, support geometry gives

    |z_j^nu-z_j|<=sqrt(d)h.                              (PTP9)

If the entire support cube of phi_j lies in Omega, evenness of that
tent around z_j cancels its unweighted first moment. The stable
density rho_nu(u)=|u|^(-d-sigma) is comparable to a^(-d-sigma) on
the cube and obeys |grad rho_nu|<=C a^(-1)rho_nu(z_j). Consequently

    int phi_j(u)(u-z_j)rho_nu(u)du
      =int phi_j(u)(u-z_j)[rho_nu(u)-rho_nu(z_j)]du,
    |z_j^nu-z_j|<=C h^2/a.                              (PTP10)

Indeed the numerator is at most C rho_nu(z_j)h^(d+2)/a and the
denominator is at least c rho_nu(z_j)h^d.

If a boundary tent is active at w, that point lies in

    B_h={w in Omega: dist(w,partial Omega)<=2sqrt(d)h}.

The two spherical boundary layers satisfy

    nu(B_h)<=C(h/a)nu(Omega).                            (PTP11)

This follows directly by integrating u^(-1-sigma) over intervals of
length O(h) about a and 2a and using nu(Omega) comparable to a^(-sigma).

Write K(w,du) for the Markov kernel in PTP7. By exact linear precision,

    d_S(w):=int (u-w)K(w,du)
           =sum_j phi_j(w)(z_j^nu-z_j).

Equations PTP9--11 therefore give

    |d_S(w)|<=C h^2/a+C h 1_(B_h)(w),
    int_Omega |d_S(w)|nu(dw)<=C (h^2/a)nu(Omega).        (PTP12)

Also every source and receiver associated with one tent differ by
at most 2sqrt(d)h, so

    int |u-w|^2 K(w,du)<=C_d h^2                        (PTP13)

pointwise on the shell. These estimates do not deteriorate for tents
with arbitrarily small m_j.

## 4. Second-order approximation of the Gaussian mark action

For the L1(dy)-valued smooth function f(w)=J_w p_C(y-Z), whitening and
the paired Gaussian difference give

    ||f(w)||_1<=C min(kappa^2|w|^2,1),
    ||D_w f(w)||_[op,L1]<=C kappa min(kappa|w|,1),
    ||D_w^2 f(w)||_[op,L1]<=C kappa^2.                  (PTP14)

Taylor expand f(u) around w before taking the norm, and average with
K(w,du). Its first-order term is Df(w)d_S(w), not an average of
absolute first-order increments. The remainder is at most
C kappa^2 int |u-w|^2 K(w,du). Thus PTP12--14 imply

    int_Omega ||S f(w)-f(w)||_1 nu(dw)
       <=C [kappa min(kappa a,1)h^2/a+kappa^2 h^2]nu(Omega)
       <=C (kappa a/N)^2 nu(Omega).                    (PTP15)

The line segment between u and w may leave Omega; the global Gaussian
Hessian bound in PTP14 still applies. The first term in the middle line
is bounded by the second both when kappa a<=1 and when kappa a>=1.

A separate constant bound follows from ||f(w)||_1<=C and the
positive nu-preserving contraction S. Therefore

    int_Omega ||S f-f||_1 nu(dw)
       <=C nu(Omega) min((kappa a/N)^2,1).              (PTP16)

This is an integrated boundary estimate. No pointwise second-order
claim is made at a boundary tent with a first-order centroid bias.

## 5. Same-law cancellation, full tails, and factor size

Self-adjointness gives, for each original sender separately,

    int_Omega (q-Sq) f nu
         =int_Omega q(f-Sf)nu.                          (PTP17)

Only the smooth observed mark action is approximated. The row can be
arbitrarily rough in both sender and mark. Applying PTP16, then |q|<=Lambda,
and summing full dyadic shells gives

    sum_j a_j^(-sigma) min((kappa a_j/N)^2,1)
       <=C kappa^sigma N^(-sigma).                     (PTP18)

The split is at a_j=N/kappa; both resulting geometric sums converge
because 0<sigma<2. The inner ball contributes at most
C Lambda mass(mu) kappa^2 r^(2-sigma), and the complementary large tail
at most C Lambda mass(mu) R_*^(-sigma). The former is bounded by
C Lambda mass(mu) tau kappa^sigma since kappa<=kappa_1; the latter is
bounded by the same quantity since R_*>=R and kappa>=kappa_0.
This proves PTP2 with every receiving tail retained.

There are O(N^d) paired features per shell, so M<=1+C J N^d. For
the literal real factorization q_N=<b(zeta),c(w)>, all b_l lie in
[lambda,Lambda], while the positive feature partition gives

    ||b(zeta)||_2<=Lambda sqrt(M),
    ||c(w)||_2<=||c(w)||_1=1.                            (PTP19)

This proves PTP3 without a signed Fourier basis or a separate
point-evaluation estimate. The features and coefficients remain the
ones fixed by the original declared observation family.

## 6. Positive-channel WFD current and a rank-independent weight clock

The positive features define genuine translation-invariant even
generators on bounded C2 tests,

    A_l f(y)=int c_l(w)J_w f(y)nu(dw).                   (PTP20)

At one fixed actual prior let P_i=mu_i*p_C and
N_(i,l)=(b_l mu_i)*p_C. Their posterior ratios lie in [lambda,Lambda].
The q_N part of the observed physical equation is exactly

    partial_s P_i|q_N=sum_l A_l N_(i,l).                (PTP21)

Fix 0<p<1 with p<=2lambda/(lambda+Lambda), R(P)=(P_0P_1)^(p/2),
and a positive output weight W with Hess(log W)>=-A Id for which the
displayed finite-annulus pairings are integrable. The fixed probability-
reference weights W=varpi^(1-p) with polynomial varpi from WFD28
Section 5 satisfy that premise at a positive Gaussian floor. The
lower log-Hessian condition by itself is NOT an integrability assertion. Let

    E=int W R(P),
    L_l=int W sum_i N_(i,l) R_i(P),
    J_l=int W sum_i R_i(P) A_l N_(i,l).

For each l, auxiliary eta_l applies the SAME A_l to every P_i and
N_(i,l), keeping b_l frozen. Integrating the audited WFD28 finite-mark
identity against c_l(w)nu(dw), then summing the channels, gives

    2 sum_l J_l-sum_l partial_(eta_l)L_l
      >=-p(2-p)Lambda E
             int min(gamma A|Lw|^2/2,1)nu(dw),
    gamma=1/(2-p).                                      (PTP22)

The equality sum_l c_l=1 removes any dependence of this WEIGHT clock
on M. Its full stable integral is finite and at most
C A^(sigma/2)||L||^sigma. This is a finite positive family of aligned
derivatives, with the same original observation prior in all channels.

As in WFD28, exact identities are first used on bounded physical mark
annuli at a positive Gaussian floor. For the full row the paired
source Bregman integrand has an integrable negative part. The combined
defect can be +infinity; no subtraction of separately infinite currents
is justified by PTP22. The constant-label complementary channel is
included in that same limiting convention.

Each L_l<=pLambda E, but summing their VALUES can still cost M.
Their aligned derivatives are separate components of a vector current.
PTP22 does not identify them as one common scalar derivative, provide
an integration domain with paid boundary fluxes, or remove a changing
physical-time label. Positivity of the features does not make these
missing identities automatic.

## 7. Actual signed residual and padded source schedule

The actual law remains q. Its q_N observed equation has the literal
signed residual A^q mu-A^(q_N)mu. For one fixed feature family,

    int ||residual_s||_1 ds
       <=C Lambda [tau+N^(-sigma)]
                 int mass(mu_s)kappa_s^sigma ds.        (PTP23)

This holds separately for every original colored submeasure, before
any original-history or birth mixing. On the declared SGC finite-floor
Gaussian family with maximal log width Z, the last clock is O(Z).
Taking N=ceil(Z^r0), tau=N^(-sigma) gives residual O(Z^(1-r0 sigma)),
M=O(Z^(1+r0 d)), and R_H=O(Z^((1+r0 d)/2)).

RPS28's positive reference padding is compatible with these features:
the reference row lambda is represented by b_l=lambda for EVERY l,
because sum_l c_l=1. Its uniform first variation bounds the resulting
signed-current source by

    C epsilon_pad^(p/2-1) Z[tau+N^(-sigma)].             (PTP24)

For epsilon_pad=Z^(-u), this tends to zero under
`r0 sigma>1+u(1-p/2)`, with all separate RPS reference and live-label
costs retained. A subsequent factor M^a, or a common-flow constant
depending on M or R_H, must still be inserted into this schedule and
paid. A selected width z much smaller than the declared maximum Z
does not inherit an endpoint bound proved only at Z.

## Provenance and remaining mathematical action

Version 1 is preserved at
`../versions/material_positive_tent_mark_averaging_v1.md`, blob
`a0412ff96c45ebeb352d436fc60005e57e0090b9`. Version 2 incorporates
`/root/product_current`'s audit clarification: the WFD application
requires legal finite-annulus pairings, or the declared probability-
reference weights that ensure them. A lower log-Hessian bound alone
does not guarantee integrability. The approximation theorem and all
constants are unchanged.

The product hats and exact partition/linear-precision identities are
already used in BMA, `research/2026-11-03-evening/root_barycentric_mark_approximation.md`,
blob `e144b94527fa310f1678fcc5f351b47e1fc720f8`, with audit
`5fba57d5888cf2561ae89be8285c4ecb20fb74a6`; both were read completely.
BMA constructs an ACTUAL NEW law by conditionally centered mark
redistribution, permits a fixed enlarged ellipticity interval, and
controls its smooth weak fidelity. PTP instead averages q reversibly
on its own stable mark space, preserves the original interval, and
retains an observed signed residual on the UNCHANGED law.

JOP28 v1, blob `b3c4e22e051f5b4007fa0949dd7400471ae1ae3b`, provides the
same second-order shell error and full stable rate through positive
Fourier/spherical averaging, but its explicit Hilbert features may have
either sign. PTP's additional conclusion is the positive partition in
PTP1 and its WFD channel application. OGQ28 v2 and RPS28 v1 provide the
unchanged-law/source conventions; WFD28 v1 supplies the exact weighted
source Bregman inequality, independently audited at
`../audits/material_audit_weighted_finite_mark_sublinear_current.md`.

The next substantive step is a legitimate integrated finite-channel
vector-current argument with every auxiliary, source and physical
boundary paid. This note supplies its positive channels and exact
error/rank tradeoff, not that missing conclusion or a target theorem.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
