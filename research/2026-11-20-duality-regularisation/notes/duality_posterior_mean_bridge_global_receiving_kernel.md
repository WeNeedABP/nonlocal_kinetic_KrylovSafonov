# Global receiving kernels for the inherited posterior-mean martingale bridge

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PMG34**.
Status: proved consequences of an EXISTING same-law auxiliary bridge;
independent audit requested. This is an alternative to the stationary
Stein dilation for each original mark. Its global receiving kernel
removes the normalized-state restriction in RVM34. Its raw Gaussian
posterior functional inequalities must not be borrowed from the
stationary-dilation bridge without proof.

## PMG1. Recovered construction, rather than a new physical law

The exact inherited sources are:

- `research/2026-10-30-second-window/root_all_dimensional_gaussian_tilt_clock.md`
  (GTC), blob **86fa7af3b306a4043b5df81885b1d35ffba045de**;
- `research/2026-10-30-second-window/clock_operational_bridge_and_endpoint_bounds.md`
  (OBC), blob **c8eef48671aee1e599c0e1840f5c5c3b80b1c0b4**;
- `research/2026-10-30-second-window/bridge_intrinsic_coefficient_energy.md`
  (BIE), blob **cdf8977e749d6fc6e3d6098fb72d64650c9360f6**;
- BIE's independent reconstruction in
  `root_audit_temperature_cohort_bridge_operational.md`, blob
  **5dd5d54903ac7cf8978d643e77e2395899837947**.

These exact sources were read for this derivation. GTC1--3 constructs
the posterior-mean martingale and its uniform ellipticity; OBC attaches
it to every unchanged original endpoint and concatenates the actual
infinite-activity law. BIE records its smooth intrinsic coordinate and
finite-row coefficient energy. The global receiving bounds below are
new deductions from those explicit formulas; the bridge construction
itself is inherited.

Fix an original exogenous mark Q and its transported row variance theta,
with c_-Q<=theta<=c_+Q. Let f be the even endpoint tilt, 0<m<=f<=M.
Use standard Brownian B under the endpoint-tilted path probability

    dP_f/dP=f(B_1)/E f(B_1).

Set t=1-s and

    h_s(x)=E f(x+sqrt(t)G),
    F_s(x)=x+t grad log h_s(x),
    J_s(x)=D F_s(x),
    a I<=J_s(x)<=A I,       a=m/M, A=M/m.              (PMG1)

The actual filled velocity increment is

    W_s=sqrt(theta) F_s(B_s),
    W_0=0, W_1=sqrt(theta)B_1,
    dW_s=sqrt(theta)J_s(B_s)dBeta_s.                   (PMG2)

The Brownian motion Beta is under P_f. The original endpoint law is
unchanged. For s<1, F_s is a smooth global bi-Lipschitz diffeomorphism,
and evenness gives F_s(0)=0. Thus conditioning on the full W past is
equivalent to conditioning on the full B past once the original row
is retained. The latter is a Markov Doob transform with the explicit
terminal conditional law below.

## PMG2. A global Gaussian lower and upper receiving bound

Conditionally on B_s=x, the normalized endpoint density is exactly

    f(z) gamma_t(z-x)/h_s(x),                         (PMG3)

between a gamma_t(z-x) and A gamma_t(z-x). Its mean is F_s(x).
Furthermore the elementary Gaussian first-moment estimate gives

    |F_s(x)-x|<=A E|G| sqrt(t)=C_* sqrt(t),            (PMG4)

uniformly in x,s and the measurable tilt. Consequently, with
u=theta(1-s) and current actual increment w_s=sqrt(theta)F_s(x),

    c gamma_(nu/2)(w-w_s)
       <=P_f(W_1 in dw | full bridge past at s)/dw
       <=C gamma_(2nu)(w-w_s).                       (PMG5)

For the lower bound use
|w-sqrt(theta)x|^2<=2|w-w_s|^2+2 C_*^2 nu in PMG3;
for the upper use
|w-sqrt(theta)x|^2>=|w-w_s|^2/2-C_*^2 nu.
The normalization constants are absorbed into structural c,C>0.
Thus for every fixed R<infinity,

    P_f(W_1 in dw | full bridge past at s)
       >=c_R nu^(-d/2)
                    1_(|w-w_s|<=R sqrt(nu))dw.        (PMG6)

This is uniform for ALL states and ALL 0<s<1. No PHI constant, normalized
current-state core, or fraction cutoff remains. The centre is the
actual conditional mean W_s. The lower and upper constants depend on
the tilt ratio and dimension, not on derivatives of f.

This assertion is about the endpoint conditional law BEFORE revealing
that endpoint. Original incoming data and the independent unrevealed
future exogenous clock may be retained. It is not a conditional law
after the endpoint has already been disclosed. OBC's endpoint
attachment preserves exactly this joint bridge/end-point law.

## PMG3. Actual arithmetic receiving heights and common balls

For a nonnegative original physical receiving height H_i, define

    U_i(s)=E[H_i(t,x,v_pre+W_1) | full bridge past].

It is a genuine martingale. From PMG6,

    U_i(s)>=c_R q^(-d/2)
       int_(|v-(v_pre+W_s)|<=R' sqrt(q)) H_i(t,x,v)dv, (PMG7)

where q=Q(1-s), and R',c_R have only structural changes from theta/Q.
For any two full current histories at the same time, if their actual
intermediate velocities V_i=v_pre,i+W_s^i satisfy

    |V_0-V_1|<=L_v sqrt(q),                            (PMG8)

their receiving lower balls share a ball of radius c sqrt(q) when R'
is chosen sufficiently large. If the native same-velocity spatial
pair barrier is at least G on that common ball, then

    U_0(s)+U_1(s)>=c_(L_v) G.                         (PMG9)

The q^(-d/2) density factor cancels its volume. Unlike RVM8, this has
no current-state core restriction. Full latent histories are allowed;
no unproved state-only representation is needed, although this bridge
does have one by its explicit invertible Doob coordinate.

At finite classical stage the common receiver ball must be in the
verified native spatial/velocity box, or its genuine omitted part must
be retained. Fixed-Q truncation and the established order of limits
handle that condition only when the actual integral bound has been
proved. PMG9 alone does not authorize dropping original receiver tails.

## PMG4. Marginal Gaussian bounds needed by the incoming heat argument

The normalized B_s density is

    gamma_s(x) h_s(x)/h_0(0),

a bounded tilt of gamma_s. Change variables w=sqrt(theta)F_s(x).
By aI<=J_s<=A I, evenness, and F_s(0)=0,

    |w|/(A sqrt(theta))<=|x|<=|w|/(a sqrt(theta)),
    a^d<=det J_s<=A^d.

It follows that the ACTUAL current marginal density obeys

    c_0 gamma_(a^2 theta s)(w)
         <=p_s(w)<=C_0 gamma_(A^2 theta s)(w).         (PMG10)

Hence the structural Gaussian lower domination used by
`root_incoming_heat_paid_by_native_history.md`, blob
**f5e70eacb0e35dbe14d1f4c0bad4adc738c002aa**, remains available.
Its small observation coefficient condition must use the new lower
variance constant a^2 c_-. All posterior masses and histories still
refer to this chosen actual bridge; one cannot switch the bridge in
an already computed history without rebuilding that history.

## PMG5. Receiver-core Schur concentration also survives

Condition on the actual normalized endpoint z_1=W_1/sqrt(theta).
The endpoint tilt cancels from the conditional Brownian path, so

    B_s=s z_1+sqrt(s(1-s))G                             (PMG11)

exactly. Define the deterministic endpoint-dependent reference

    c_s(W_1)=sqrt(theta)F_s(s W_1/sqrt(theta)).

The Lipschitz bound in PMG1 gives, on this conditional endpoint fibre,

    |c_s(W_1)|<=A s|W_1|,
    |W_s-c_s(W_1)|<=A sqrt(theta s(1-s))|G|.           (PMG12)

The second inequality is a pathwise consequence of the representation
PMG11. It gives a Gaussian length tail; an exact reverse regression
E[W_s|W_1]=sW_1 is NOT claimed for this alternative bridge.

For the original future clock set

    beta=S1/(S0+q), K=S2-S1^2/S0,
    D_q=S2-S1^2/(S0+q), q=Q(1-s).

The exact scalar identity

    beta^2 Qs(1-s)
       =s S0/(S0+q) (D_q-K)<=D_q-K                     (PMG13)

shows that the regressed actual bridge noise in the spatial coordinate
is at most a structural Gaussian-length noise with variance D_q-K.
Its independent Gaussian observer contributes variance 2bD_q.
If both true sender and receiver velocities are bounded by V, then
v_pre+c_s(W_1) has length at most (1+2A)V, so the sheared spatial
reference remains within C rV of the actual spatial coordinate.

Thus the same conditional receiver-core classifier has noise scale
bK+(b+C_*)(D_q-K). The separate two-strict-future and mixed-current
clock exponents in MSG34/RCG34 survive, with changed structural
constants. Endpoint feature domination follows from arithmetic-height
Jensen exactly as in RSC12. The true endpoint density is unchanged,
so receiver-core mass still has the factor
min(1,V^d Q^(-d/2)). No intermediate-velocity tail is discarded.

## PMG6. Source/matrix ledger that survives, and what does not follow

Per original fraction, the covariance is theta J_s^2; per original
operational amount eta=Qs it is A_eff=(theta/Q)J_s^2, uniformly elliptic
with structural constants. The arithmetic height U_i is a martingale
on this same filtration. Its convex feature source is the ordinary
nonnegative F''(U_i)d<U_i>/2, including any finite initial disclosure
if the formulation retains one. At a bounded capped finite stage,
all functions are smooth for s<1 and the endpoint is reached by the
same martingale convergence as OBC. The KW formulation also applies
without change.

Accordingly the original-matrix local source completion, Gaussian
observed signed-Hessian no-log bound, finite height entrance identity,
and physical signed Palm mean cancellation use only properties that
this bridge supplies. Their constants use the new ellipticity range.
This verifies the algebraic inputs for rebuilding a finite signed
rectangle with this bridge. It is not a claim that every detailed
limiting step from another bridge has already been re-audited.

A real tradeoff remains. In the current W coordinate, PMG10 compares
p_s to Gaussians of DIFFERENT variances. It does not express p_s as a
bounded tilt of one fixed Gaussian. Conditioning on an affine Gaussian
observation of W therefore does not automatically yield the bounded-
tilt Gaussian posterior used in the stationary SDR source-paid
Poincare/logarithmic-Sobolev arguments. In the B coordinate the prior
is a bounded Gaussian tilt, but the observation centre F_s(B) is
nonlinear. Those conditional functional inequalities need a new proof
or an explicitly retained extra cost. Marginal Gaussian bounds alone
are insufficient to import them.

One possible separation is to use this inherited posterior-mean bridge
on a fixed original mark band and the stationary dilation on its
complement. Such a choice depends on the ORIGINAL mark, not on the
age of an individual observer; it preserves the physical endpoint and
common signed mean. Any resulting graph must keep the chosen bridge
and its literal source on each band. An age-dependent switch would
introduce an additional boundary and is not licensed here.
