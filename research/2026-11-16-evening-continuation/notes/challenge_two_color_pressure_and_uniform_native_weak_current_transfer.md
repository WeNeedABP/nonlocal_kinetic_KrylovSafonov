# Two-color pressure and uniform weak transfer for the same native field

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **BWT**, version 1.
Status: exact actual-law identities and quantitative weak-current bounds;
author checked; independent audit requested.

The bounded-coordinate pressure identity BPA does not turn a readable
spatial BIT into a readable velocity coordinate. This note keeps the
two color measures together. It proves a complete signed-current
transfer from the native harmonic field to its immutable bit,
uniformly at every positive spatial observation scale. It also
computes the literal product-source term and identifies the exact
second carrier term that cannot be discarded.

## BWT1. Actual law, strip and test class

Use BPA's one-dimensional original full-row law, at every
0<sigma<2, and its endpoint ground

    g(v)=c_g <v>^(-1-sigma),       beta(v)=arctan(v),

where c_g>0 is fixed and structural. This includes the native
normalizing constant; multiplying g by a fixed constant changes
none of the ground-generator identities.

All paths, physical jumps and their full receiving tails remain
original. Let I in {0,1} be an immutable tag measurable at its
cohort's genuine birth. We work first on a bounded open strip J
AFTER the last external cohort birth. The original descendants
are not killed at later exits. A finite mixture of actual
product-born cohorts is allowed.

Write

    dmu_t=g(v)dM_t(x,v,I),    mu(dt,dz)=dt dmu_t(z),
    V_g=L_qg/g,   L^gF=g^(-1)L_q(gF)-V_gF.

The coefficient may retain its actual history. For the native
application it is exactly the all-mark smooth row at the fixed
classical stage. BPA proves

    |V_g|+|L^g beta|+Gamma_g beta<=C,
    sup_(|v|>R)|v|g(v)<=C R^(-sigma).                 (BWT1)

Let U be ONE bounded classical field, 0<=U<=1, satisfying

    (partial_t+v partial_x+L^g)U=0                   (BWT2)

on the prereward strip containing J, with its actual full-jump
energy finite there. For the native application this is NLA's
same fixed-future reward field; no fitted replacement is made.
The original weighted Ito identities below are part of that
classical interface. No arbitrary measurable-row existence
theorem is invoked.

Set

    delta=integral_J E[g(V_t)|U(t,X_t,V_t)-I|]dt,
    W=integral_J E[g(V_t)Gamma_g U(t,X_t,V_t)]dt.     (BWT3)

NLA's bounded positive prefix factor transfers its same-law
fidelity and energy to this endpoint-grounded original measure,
so delta+W<=C d_j in the exact native order.

For distributions on J times R define

    ||T||_(-1,1;J)
       =sup |<T,psi>|,

where psi ranges over C_c^1(J times R) with
||psi||_infinity+||partial_t psi||_infinity+
||partial_x psi||_infinity<=1. Every asserted weak bound uses
THIS FIXED smooth test class. Posterior-dependent multipliers,
scale-dependent tests with growing derivatives, boundary traces
and absolute-value currents are not included.

## BWT2. One weighted observation and both fields

Fix any epsilon>0 and the same positive Gaussian spatial
kernel k_epsilon as in BPA. At time t, output y, let p be
the density of the endpoint-grounded observation

    Y=X_t+epsilon Z,

with Z independent. Conditional expectations below refer to
this ONE weighted original posterior. For A=I or A=U define

    u_A=E_mu[A|t,Y=y],       b=E_mu[beta(V)|t,Y=y],
    j=p E_mu[V|t,Y=y],

    C_A=p E_mu[(A-u_A)(beta-b)|t,Y=y],
    J_A=p E_mu[V(A-u_A)|t,Y=y],
    J_beta=p E_mu[V(beta-b)|t,Y=y],

    F_A=p E_mu[V(A-u_A)(beta-b)|t,Y=y].              (BWT4)

Also set

    pi_A=p E_mu[(A-u_A)^2|t,Y=y],
    K_A=p E_mu[V(A-u_A)^2|t,Y=y].                    (BWT5)

All displayed physical fluxes are absolutely integrable because
A and beta are bounded and |v|g(v) is bounded. There is no
unweighted first moment requirement. At fixed epsilon the
convolved moments and quotients have their ordinary local
derivatives, as justified in BPA2.

We use the bilinear jump square

    Gamma_g(A,beta)
      =integral (A_post-A_pre)(beta_post-beta_pre)
                        q(w)g(v+w)/g(v)|w|^(-1-sigma)dw.

For I it is identically zero: the tag does not change at a
physical jump. For U it is the actual full-mark bilinear
energy, with no receiving cutoff.

## BWT3. Exact mixed and variance currents

The common harmonicity BWT2, or immutability when A=I, gives
the original weighted moment sources

    c_A=E[k_epsilon g V_g A],
    c_(A beta)
      =E[k_epsilon g
            {A L^g beta+Gamma_g(A,beta)+V_g A beta}]. (BWT6)

The expectation is over the actual current original histories.
The product rule for gU beta supplies BWT6 directly; the
canonical drift in L^g is retained.

Subtracting the first moment products gives

    partial_t C_A+partial_y F_A
          +J_A partial_y b+J_beta partial_y u_A
                                                =R_A,     (BWT7)

    R_A=E[k_epsilon g(A-u_A)L^g beta]
        +E[k_epsilon g V_g(A-u_A)(beta-b)]
        +E[k_epsilon g Gamma_g(A,beta)].                    (BWT8)

Likewise the exact conservative variance identity is

    partial_t pi_A+partial_y K_A
                +2J_A partial_y u_A
         =E[k_epsilon g Gamma_g A]
                  +E[k_epsilon g V_g(A-u_A)^2].            (BWT9)

The spatial noise is held FIXED while differentiating physical
time. These equations contain no moving-copy heat term. If the
noise scale moves with time, its extra generator must be restored.

Define the complete signed currents

    Ccal_A^epsilon=J_A partial_y b+J_beta partial_y u_A,
    Vcal_A^epsilon=2J_A partial_y u_A.                       (BWT10)

The two terms in Ccal are one paired transport expression.
BWT7 does not estimate them separately.

## BWT4. Uniform weak transfer from U to I

Put Delta=U-I and
d_epsilon(t,y)=E[k_epsilon(y-X_t)g(V_t)|Delta|].
Then integral d_epsilon=delta. Conditional expectation gives

    |u_U-u_I|<=d_epsilon/p,
    |C_U-C_I|<=C d_epsilon,
    |pi_U-pi_I|<=C d_epsilon.                              (BWT11)

For every R>=1, elementary expansion of the flux differences gives

    ||J_U-J_I||_1+||F_U-F_I||_1+||K_U-K_I||_1
                         <=C[R delta+R^(-sigma)].          (BWT12)

Here and below norms integrate J times the whole output line.
To verify BWT12, split the velocity factor at R. On |V|<=R,
the relevant centered-field differences are bounded by
C(|Delta|+E_mu[|Delta||Y]); after posterior averaging their
integral is C R delta. In the tail use boundedness of all
field factors and BWT1 against the ORIGINAL unweighted cohort
mass. Terms such as E[|V||Y]E[|Delta||Y] are handled by the
same split; no false conditional independence is used.

For a= sigma/(1+sigma), optimizing R gives

    all three flux norms <=C(delta^a+delta).                (BWT13)

For the non-energy part of R_U-R_I, BWT1 and conditional
centering give an L1 bound C delta. The full bilinear energy
is paid by the actual mark Cauchy--Schwarz inequality:

    integral_J E[g |Gamma_g(U,beta)|]dt
      <=W^(1/2)
           {integral_J E[g Gamma_g beta]dt}^(1/2)
      <=C sqrt(W).                                        (BWT14)

Subtract BWT7 for U and I, then test in the exact class BWT1.
Equations BWT11--14 prove

    BOX:
    ||Ccal_U^epsilon-Ccal_I^epsilon||_(-1,1;J)
              <=C[delta^a+delta+sqrt(W)].                  (BWT15)

This bound is UNIFORM in every epsilon>0.

Subtracting BWT9 instead, the potential-source difference
is at most C delta and the full square source is exactly W.
Therefore

    BOX:
    ||Vcal_U^epsilon-Vcal_I^epsilon||_(-1,1;J)
              <=C[delta^a+delta+W].                        (BWT16)

These are signed distributional transfers of the same
native field. They do not assert convergence of either
separate summand, convergence of absolute work, or a
bound after multiplying by an unbounded posterior score.

In particular, delta+W<=C d_j implies BWT15--16 tend to
zero uniformly in epsilon as d_j tends to zero. No uniform
derivative bound for U or for a posterior is needed.

## BWT5. What spatial bit readability actually pays

For A=I write u=u_I and

    q_epsilon=p u(1-u)=pi_I,
    e_epsilon=integral_(J times R) q_epsilon.               (BWT17)

The binary identity E[|I-u||Y]=2u(1-u) is important:
it gives LINEAR rather than square-root estimates

    |C_I|+|R_I|<=C q_epsilon.                              (BWT18)

The same full-tail split as BWT12 gives

    ||F_I||_1+||J_I||_1+||K_I||_1
                         <=C(e_epsilon^a+e_epsilon).       (BWT19)

Consequently

    ||Ccal_I^epsilon||_(-1,1;J)
       +||Vcal_I^epsilon||_(-1,1;J)
                         <=C(e_epsilon^a+e_epsilon).       (BWT20)

If the SAME actual population has I=theta(t,X_t) almost
everywhere, then e_epsilon tends to zero by the continuous
approximation/conditional-expectation argument used in BPA3,
now applied to the bounded spatial bit. This requires NO
readability of beta(V). Thus exact bit readability forces

    J_I partial_y b+J_beta partial_y u ->0,
    2J_I partial_y u ->0,                                  (BWT21)

in distributions. The first statement is a vanishing SUM.
It does not imply J_beta partial_y u tends to zero separately.

The native prelimit statement retains the same decoder. If
0<=theta_j(t,x)<=1 is its known spatial predictor and

    d_theta=integral_J E[g|theta_j(t,X_t)-I|]dt,

then using theta_j(t,Y) as a competitor gives

    e_epsilon<=2d_theta+2D_(theta_j,epsilon),

    D_(theta_j,epsilon)
      =integral_J E[g|theta_j(t,X_t+epsilon Z)
                                -theta_j(t,X_t)|^2]dt.     (BWT22)

This is the exact actual noisy spatial debit in IFC6. The
ordinary fidelity d_theta=O(d_j) does not pay D. Uniform
weak transfer BWT15 does not change that fact. Choosing a
tiny observation scale separately after each classical
index is not a replacement for the prescribed native
observation order.

## BWT6. Literal first-product source term

If observations include an external first-birth strip,
retain its genuine source. Assume here, as in the native
finite-rate birth construction, that its time marginal
has a density; atomic birth-time product rules need their
additional actual jump faces.

Suppose the original incoming colored birth measure is

    B_i(dt,dx,dv)=m_i(t,dx) r(v)dv dt.

Set a_*=integral g(v)r(v)dv and
eta(v)=g(v)r(v)/a_*. Let beta_*=integral beta(v)eta(v)dv;
it is zero for the native symmetric Student receiver.
For the weighted source define its convolved masses

    A_src=a_* k_epsilon*(m_0+m_1),
    B_src=a_* k_epsilon*m_1.                              (BWT23)

In the I-beta mixed equation BWT7 the EXACT additional
source term is

    S_(I beta)
                =(beta_*-b)(B_src-u A_src).                (BWT24)

This can have either sign. The fresh receiver's positive
beta variance is absent from BWT24: I and beta are
independent at that literal product birth conditional
on the unblurred birth position, and the displayed
centering gives exactly this formula.

For U the incoming term is instead the actual receiving
integral of (U-u_U)(beta-b). The difference between its
source and BWT24 is bounded by

    C[delta_src,epsilon
                   +A_src d_epsilon/p],                  (BWT25)

where delta_src,epsilon is the genuine source convolution
of g|U-I|. Even if its total mass is paid by the native
literal-source fidelity, the second term is an
ORDINARY-POSTERIOR-TO-SOURCE trace. It is not bounded
by ordinary delta without a justified A_src/p estimate.
The after-birth strip in BWT1 deliberately has no such
unpaid source face; no source measure was silently
substituted there.

## BWT7. Repeated actual product resets: damping, not a bit source

With the native normalizing constant, the actual original row
contains the product subchannel g(v)r(u)du, with its unchanged complementary
physical row retained. In the algebraic natural generator
L^g, that channel becomes the constant-rate reset

    R F(v)=a_*[integral F(u)eta(u)du-F(v)].                  (BWT26)

The remaining canonical drift is whatever the exact
generator subtraction requires; it is not declared zero.
The original endpoint-grounded evolution also retains
its complete bounded potential V_g. Thus using BWT26
does not change the original paths or endpoint weights.

At fixed time and fixed spatial blur, BWT26 leaves BOTH
colored spatial masses unchanged. Its contributions are

    reset source of p = reset source of p_I =0,
    reset source of m_beta=a_*[beta_*p-m_beta],
    reset source of m_(I beta)=a_*[beta_*p_I-m_(I beta)].

Consequently its contribution to the mixed equation is

    reset contribution to R_I=-a_* C_I.                   (BWT27)

The incoming product part has zero mixed source, and the
outgoing part supplies precisely this damping.

For the beta variance, in contrast, the reset contributes

    a_*p[Var_eta(beta)+(beta_*-b)^2]
                                      -a_* pi_beta.       (BWT28)

The strictly positive fresh-velocity variance is real.
It belongs to the velocity pressure equation. For the
binary spatial variance pi_I, the reset contributes
EXACTLY ZERO. More generally every differentiable
functional of the two spatial masses p_0,p_1 alone,
including any perspective convex entropy of p_I/p,
has zero instantaneous contribution from the conservative
reset operator R in BWT26.

For the ORIGINAL endpoint-grounded marked channel, the potential
a_*-g(v) remains in addition to R. Its mixed and binary-variance
contributions are bounded by C q_epsilon as in BWT18. They have
not been discarded. The exact zero assertions concern R, or its
literal constant-rate realization on the conservative natural law;
they are not assertions that a raw endpoint-weighted velocity jump
preserves weighted mass.

This is an actual generator identity for literal
same-population resets, not an arbitrary-prior
counterexample. It pinpoints why positive product
velocity production cannot be inserted as a positive
binary-spatial source. Transport through the paired
current BWT7 is the missing connection.

## BWT8. Remaining one-sided transport question

BWT15--16 pay the SAME-field weak transfer and BWT20
identifies the exact bit-readable limiting equation.
A possible positive argument must still control

    J_I partial_y b

well enough to extract a one-sided estimate on
J_beta partial_y u, or use a different functional
that retains both terms and the actual positive
velocity source BWT28.

Small L1 norm of J_I does not suffice because
partial_y b can diverge with the observation scale.
BWT15 controls a complete signed distribution only.
Multiplying it by partial_y u, a fitted posterior
logarithm, a moving carrier cutoff, or a coefficient
with an unbounded derivative is an additional
mathematical operation whose cost has not been paid.

Likewise BWT24 is a signed source trace rather than
a positive lower face. Any claim that it vanishes
must use the true source/ordinary interface, not
ordinary-time Borel readability alone.

These are precise remaining obligations, not a
refutation of every entropy or transport method.
No target Holder estimate or admissible target
counterexample is claimed.

## Sources and provenance

- BPA v2, `challenge_full_tail_bounded_coordinate_pressure_anomaly.md`,
  blob `ab4a901b59b43e2b6a51d6d3433ecdd8a5466f4a`.
  Its exact v1 is independently audited at
  `../audits/fourier_audit_full_tail_bounded_coordinate_pressure_anomaly.md`,
  blob `58bb6ba8916a57dabae6a81252530c78b07836ba`.
- NLA v2,
  `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
  Same fixed future reward, full actual energy and original/natural
  bounded-prefix comparison.
- NCM,
  `../../2026-11-15-continuation/notes/native_compact_color_mass_and_the_actual_output_bridge_cost.md`.
  Unchanged complete first-product descendants and endpoint ground.
- QSA/VRA/MC/RPM, exact source bindings in BPA, provide the earlier
  pressure, entropy, monotone covariance and physical-current algebra.
  BWT does not claim those general identities as new.
- IFC v1, `challenge_iterated_forecast_corrections_and_weighted_spatial_reachability.md`,
  blob `5adba58800b2772c59c101b9b80e2585390e0561`,
  for the named same-decoder spatial debit, not for an upper bound.

The contribution recorded here is the binary-linear mixed
remainder, the full-tail uniform weak transfer BWT15--16,
and the exact genuine-source/reset accounting attached
to that transfer. The native current remains open.

Fixed project deadline: 17 November 2026, 05:39:07 UTC.
