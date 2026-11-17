# Exact kinetic slope forcing and the score squares left after pressure payment

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **SLO27**, version 1.
Status: complete auxiliary identities and a sharpened retained inequality;
independent audit requested. The exact target remains unresolved.

The scalar Bessel supersolution in BND27 discards genuine kinetic
information. This note records that information at the SAME full natural
law, full velocity feature, partial Student observation, and original
immutable color. It also retains the observation-score squares not used
by the pressure contraction. No sign is assigned to a moment commutator
or to a literal old-parent source.

## 1. Actual mixed-dimensional law and notation

Use PCM27/PJF27 and BAM27: the full ambient velocity is in R^D, the
observed position is PX in R^m, and PP^T=Id_m. The physical motion is
X'=V with the complete natural row Q, including its canonical drift,
all receiving tails, and genuine constant reset. The original bit I is
immutable. At a fixed positive Student width observe

    Y=PX+epsilon Z_m,
    k_epsilon(r)=c epsilon^(beta-m)
                          (epsilon^2+|r|^2)^(-beta/2), beta>m.

The physical prior is the actual ordinary cohort unless an external
source is explicitly added in Section 5. Let rho(t,y) be its output
density and write E_y for its full posterior. Define

    p=E_y I, mu=E_y V, A=V-mu, Sigma=E_y[A A^T],
    c=E_y[(I-p)A], b=Sigma^(-1)c,
    F=p+b dot A, e=I-F, R=int rho E_y[e^2]dy.

The full covariance floor in PCM makes Sigma invertible. All expressions
below also make sense wherever the full affine Gram is positive. Put

    D_t=partial_t+(P mu) dot grad_y,
    K=grad_y mu                     (a D-by-m matrix),
    g=grad_y p-K^T b                 (an m-vector),
    ell=E_y[L_Q V],
    Xi=E_y[A(L_Q V)^T+(L_Q V)A^T+Gamma_Q(V)],
    f=E_y[(I-p)L_Q V].

For j=1,...,m define the D-by-D matrices and D-vectors

    T_j=E_y[A A^T (P A)_j],
    D_j=E_y[(I-p)A(P A)_j],
    H_j=E_y[e A(P A)_j].

Thus D_j=H_j+T_j b. The tensor H here is the TRANSPOSE of PJF's
m-by-D convention: its columns are H_j. This convention will be kept
throughout the note.

PJF/BAM's hypotheses with p_*>=4 and beta+p_*<D+2 sigma imply all
third moments used in the moment equations. NVR supplies the complete
natural estimates |L_Q V|<=C<V> and tr Gamma_Q(V)<=C<V>^2. Fixed
positive observation widths permit all displayed copied spatial
derivatives without differentiating Q.

## 2. Exact normalized zeroth, first, and second moment equations

For the ordinary cohort the following identities hold distributionally
in time and pointwise in the smoothed spatial coordinate:

    partial_t rho+div_y(rho P mu)=0,                          (SLO1)

    D_t p=-rho^(-1) div_y(rho P c),                          (SLO2)

    D_t mu=ell-rho^(-1) sum_j partial_j(rho Sigma P^T e_j),  (SLO3)

    D_t Sigma+K P Sigma+Sigma P^T K^T
               +rho^(-1) sum_j partial_j(rho T_j)=Xi,       (SLO4)

    D_t c+K P c+Sigma P^T grad_y p
               +rho^(-1) sum_j partial_j(rho D_j)=f.        (SLO5)

Here e_j in SLO3 is the jth coordinate vector in R^m, not the regression
residual. No positivity of Xi is claimed: it contains both drift-covariance
terms and the positive jump bracket.

To derive these formulas, convolve the exact phase moment equations for
1, I, V, I V, and V V^T with the SAME spatial kernel. For example, the
transport flux of I V is E_y[I V(PV)^T]. Its expansion is

    p mu(Pmu)^T+mu(Pc)^T+c(Pmu)^T
                                      +p Sigma P^T+[D_1,...,D_m].

Subtract p times the mean-velocity equation and mu times the color
continuity equation. This gives SLO5, including the term K P c. The
analogous centered expansion of the V V^T equation gives SLO4 with
both K P Sigma terms and the full third centered moment. The collision
identity

    L_Q(V V^T)=V(L_Q V)^T+(L_Q V)V^T+Gamma_Q(V)

gives exactly Xi after centering. These derivations use only actual
phase moment equations, not a projected generator or a frozen posterior.

## 3. Exact equation for the optimized affine slope

Insert c=Sigma b and D_j=H_j+T_j b into SLO5 and use SLO4.
The K P Sigma b terms cancel. Expanding the derivative of rho T_j b
cancels the derivative of rho T_j multiplied by b. The result is

    BOX:
    Sigma[D_t b+P^T g]+sum_j T_j partial_j b
            =f-Xi b-rho^(-1) sum_j partial_j(rho H_j).       (SLO6)

This is a complete slope-forcing equation. It retains the same pressure
whose contraction is the risk transport current. In particular, replacing
the right side by a native-small relative moment would omit the common
third moment and covariance structure already identified in RCM/NRT.

The vector g is the centered intercept score, since exactly

    partial_j F=g_j+(partial_j b) dot A.

Consequently

    E|grad_y F|^2=G_0+G_b,
    G_0=int rho |g|^2dy,
    G_b=int rho sum_j (partial_j b)^T Sigma(partial_j b)dy.  (SLO7)

The actual transport current uses ONLY the second component:

    T=2 int rho sum_j H_j dot partial_j b dy,
    |T|<=2 sqrt(Pcal G_b),
    Pcal=int rho sum_j H_j^T Sigma^(-1)H_j dy.               (SLO8)

The conditional affine score identity pays G_0+G_b globally at every
fixed epsilon. It does not erase SLO6's material derivative or third
moment term.

## 4. A sharpened paid Bessel inequality with both unspent squares

Assume PJF/BAM's exact original-color pressure payment

    Pcal<=A_epsilon R+B_epsilon J,
    J=E[b(Y)^T Gamma_Q(V)b(Y)],

and choose Bbar=B_0 epsilon^(-eta) dominating both A_epsilon and
B_epsilon, where eta=4 beta/p_*. Set nu=beta-m and

    L_nu=partial_epsilon^2+(1-nu)epsilon^(-1)partial_epsilon,
    E_n=int rho E_y[|partial_epsilon F|^2]dy,
    C_phys=2 C_L+1/4.

SEE27, with observation dimension m and full feature dimension D, says

    L_nu R=-2(E_n+G_0+G_b).                          (SLO9)

The fixed-width physical ledger is -R_t=T+C_I with
C_I<=2 C_L R-J/2. Young's inequality at the SAME prior gives

    |T|<=4 Bbar G_b+Pcal/(4 Bbar)
                       <=4 Bbar G_b+R/4+J/4.

Therefore the stronger retained supersolution is

    BOX:
    R_t>=2 Bbar L_nu R-C_phys R+J/4
                                       +4 Bbar(E_n+G_0).   (SLO10)

Here R_t is at FIXED observation width. The positive normal-noise
predictor square E_n and centered-intercept square G_0 were not used by
the pressure contraction; both survive. Dropping them recovers BND27.

This strengthening alone does not remove BND's boundary obstruction.
For a time-frozen product law, b=0, G_b=0, J=0, and E_n+G_0 is the
ENTIRE extension energy. The first and last terms on the right of SLO10
then cancel exactly. Such a frozen law is excluded by the genuine kinetic
equation in Section 6, rather than by SLO10 considered in isolation.

## 5. A literal external source and its refit vector

Suppose an additional signed phase source S_t acts on the same current
cohort, with its original label records. For a scalar/vector/tensor
observable psi define the copied source numerator

    s_psi(y)=int k_epsilon(y-Px) psi(i,v;y) S_t(di,dx,dv).

The y-dependent centered factors in psi are the CURRENT p, mu and b.
The normalized source contributions to p, mu, Sigma and c are respectively

    (s_I-p s_1)/rho,
    (s_V-mu s_1)/rho,
    (s_(A A^T)-Sigma s_1)/rho,
    (s_((I-p)A)-c s_1)/rho.

On forming the slope equation, the terms containing s_1 cancel because
c=Sigma b. Thus SLO6 acquires precisely

    +rho^(-1) s_(e A)                                (SLO11)

on its right. For a renewal source S_t=(B_t-nu_t)/h, the current-law
part is zero by the affine normal equations; the surviving vector is

    (h rho)^(-1) int k_epsilon(y-Px) e(y,v)A(y,v)
                                                   B_t(di,dx,dv).

It is the LITERAL incoming parent's refit vector. It has no generic sign
and cannot be replaced by a same-current product vector. Similarly the
forward risk ledger acquires exactly int s_(e^2)(y)dy. For this renewal
source that equals

    h^(-1)[R_(B_t)+E_(B_t)(F_(B_t)-F_(nu_t))^2-R_(nu_t)].

Thus SLO10 must retain this same source contribution. The normal equations
justify the refit identity at the incoming prior; neither its risk nor its
coefficient vector is silently identified with that of the current law.

## 6. Nonzero forcing at a genuine product birth

Consider the admissible constant original row q=1. Its full natural
generator is independent of x, and eta_D proportional to g_D^2 is
invariant by the symmetric identity

    eta_D(v) Q(v,v') nu(v'-v)
                          =const g_D(v)g_D(v')|v'-v|^(-D-sigma).

At a genuine product birth with centered receiver eta_D, arbitrary
original spatial colors, and the same partial Student observation,

    mu=0, Sigma=Sigma_eta, c=0, b=0,
    D_j=H_j=0, f=0.

Here f vanishes by product independence; invariance also gives ell=0.
All statements refer to the birth and its immediate right derivative,
not to a fictitious persistent product law. SLO5--6 yield exactly

    partial_t c=-Sigma_eta P^T grad_y p,
    partial_t b=-P^T grad_y p.                       (SLO12)

Thus a nonconstant spatial color posterior immediately creates affine
velocity slope. The full reset work then acts on that slope. SLO12 is
the genuine kinetic constraint missing from the frozen two-atom
functional calibrations of BND/SEE.

For general q, the exact f and Xi terms remain. Their full natural
growth bounds and the paid original-color moments are available; no
uniform spatial derivative of q is assumed. A complete hypocoercive
estimate must jointly use SLO6, its pressure divergence, the retained
work J, and the score squares in SLO10, or provide a different actual
boundary mechanism. This note does not make that final inference.

## 7. Legality and exact continuation point

At fixed positive width, kernel-relative spatial derivatives are bounded.
Moment equations up to order two require only third velocity moments for
transport, and the full generator bounds quoted in Section 1 for
collision production. They therefore hold against compactly supported
time tests after the standard moment localization. On compact output
sets rho and the conditional affine Gram are positive and continuous in
y; PCM supplies a uniform positive covariance floor on buffered time
strips. The resulting normalized product rules hold locally in time,
and the copied equations give the required absolutely continuous versions.
The global squares in SLO7--10 are controlled by the affine score
projection. No unlisted integration by parts against an unbounded
coefficient or differentiation of the original rough row is used.

The next executable test is to pair SLO6 with a same-law derivative of
the affine predictor, retaining its full third-moment and pressure
divergence terms. A proposed positive spatial term must survive all of
those pairings and the literal source SLO11. Merely reapplying Cauchy
to SLO8 returns the already documented absorbing-noise boundary gate.

## Sources and provenance

- PCM27 v1, `6cc817637fb8b69842e01e71e1bdaba4457a3731`;
  full-V covariance under partial observation and the exact mixed current.
- PJF27 v1, `0352461eec735d72ba6aaee31b351df48c361325`;
  full-feature two-color pressure payment and true reset work.
- BAM27 v1, `411ff2a60d1f636cd59959d7b51bb281222bd43a`;
  source-location-uniform conditional moments without hidden observations.
- SEE27 v1, `bba22b78d98bab5da37db48fb3fcd6a37c871b9a`;
  exact extension identity and separate boundary flux.
- BND27 v1, `a4aef614305a92f05e037910e5e8cd9f69ee95dd`;
  scalar paid Bessel supersolution and its nonclosure calibration.
- ZAF26 v2, `d2c5c15fb8a85feff665ae64adb598835bb55ad9`;
  complete physical affine ledger, drift sector, and incoming refit.
- RCM, `6a58bda45bad44d86055b78a5026950acd5591a7`, and NRT26 v2,
  `d99aef6957edf3636b80bf65816502af35d1a196`;
  inherited exact colored moment equations and the common commutators.

All new normalized cancellations and the unspent-square constants are
derived above. The covariance and moment sources do not by themselves
resolve the native coarse/fine communication problem.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
