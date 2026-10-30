# Conditional velocity entropy: a paid terminal edge and its exact range debit

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary bound and exact chronological identities;
independent audit requested. The signed base-current estimate remains open.

Inputs: DBP's clock-compatible moment reduction, NAC's reduced non-A
clock, WIC/BCI, and the fixed-terminal families of TSC. This note uses
the actual law throughout. Its terminal bound is uniform in spatial
Gaussian smoothing. Its chronological identity shows precisely where
the subtracted base entropy goes.

**Sign caveat.** NAC16--17 bound finite A entropy production FROM ABOVE.
When WIC's positive anti-heat Fisher is isolated by subtracting physical
range production from a total entropy edge, that A production appears
with a MINUS sign. NAC's upper bound does not bound this opposite sign.
The exact A term is retained below; it is not claimed paid in that
rearrangement.

## CBT1. A terminal conditional-entropy bound independent of base smoothing

Let mu and nu be finite phase measures, with

    0<=nu<=mu/h,     mass(mu)<=2,     mass(nu)<=N_*.

Observe position with any common positive Gaussian covariance e I and
velocity with the ONE fixed covariance R^2 I, independently. Write
m,n for the phase densities, m_X,n_X for their base marginals, and

    C_(e,R)=integral n log(n/m)-integral n_X log(n_X/m_X).
                                                               (CBT1)

Mass-normalization constants cancel in this difference. It is the
nonnegative conditional velocity relative entropy, defined directly
by disintegration even when a separate unobserved base entropy is
not finite.

At each observed x, let mu_x and nu_x be the probability laws of the
LATENT velocity before velocity observation, conditional on that x
under the two populations. Convexity of relative entropy under a
common mixture, using the product coupling nu_x times mu_x, gives

    KL(n(.|x)||m(.|x))
      <=integral nu_x(dv)mu_x(dw) |v-w|^2/(2 R^2)
      <=[integral |v|^2 dnu_x+integral |w|^2 dmu_x]/R^2.

Multiplying by n_X and integrating proves

    C_(e,R)<=R^(-2) [integral |v|^2 dnu
                   +integral n_X(x) E_mu(|V|^2|x) dx].   (CBT2)

The second term is the |V|^2 integral of a measure of total mass
mass(nu), dominated by mu/h: lift n_X/m_X back through the common
position observation. Thus both terms in CBT2 are controlled by the
SAME latent old velocity moment, uniformly in e. In particular

    C_(e,R)<=2 (h R^2)^(-1) integral |v|^2 dmu.           (CBT3)

DBP supplies the sharper bound. If integral exp(eta |v|)dmu<=M_eta
for some eta>0, any measure kappa<=mu/h of mass at most N_* satisfies,
for L>=0,

    integral |v|^2 dkappa
       <=N_* L^2+C_eta h^(-1) exp(-eta L/2) M_eta.

Choose L=2 log(1/h)/eta for 0<h<=1. Applying this twice in CBT2 yields

    C_(e,R)<=C_(R,eta,N_*,M_eta) [1+log(1/h)]^2.          (CBT4)

For NAC, these estimates may first be applied conditional on N_0.
The bound mass(nu)<=a_max is deterministic there. Conditional velocity
moments need not be uniformly bounded over clocks; averaging CBT2 or
the displayed tail estimate uses DBP's UNCONDITIONAL exponential
moment and gives CBT4 for the expected conditional entropy. No uniform
conditional-clock exponential moment is asserted.

At the physical terminal time t, the actual populations are
mu_t=E[(2-W_t)delta_(X_t,V_t)] and nu_t=E[Z_h(t)delta_(X_t,V_t)].
Their DBP cap and NAC mass bounds are exactly those just used. Hence
the terminal conditional-velocity edge is paid as e decreases to zero.

For THIS capped pair there is an even simpler and stronger estimate.
If H_phase^can and H_X^can denote the canonical finite-mass relative
entropies, the chain rule and h n<=m give

    0<=C_(e,R)=H_phase^can-H_X^can
       <=H_phase^can<=N log(M/(h N)),                    (CBT4a)

with the value zero at N=0. Since M<=2 and N<=N_*, this is at most
`N_* log(1/h)+2/euler`. It needs no velocity moments and is valid for
every common observation. Even without a pointwise bound on a
conditioned N, the jointly concave function N log(M/N) gives the
same O(1+log(1/h)) estimate after averaging whenever the averaged
masses are bounded. Thus CBT2--4 remain useful Gaussian mixture
bounds in their broader moment scope, but are quantitatively
redundant for the present capped terminal pair. The stronger cap
also bounds the FULL canonical phase entropy; its effect must not
be confused with a payment of the chronological base current.

## CBT2. The current-coordinate future covariance

Fix a physical terminal t, condition on the complete non-A clock N_0,
and fill only its jumps. Work first with e>0. At physical time s<t,
the current-coordinate covariance corresponding to terminal covariance
diag(e I,R^2 I) and future Gram temperature theta is

    S_s^t=[ E_s  B_s ; B_s  C_s ] tensor I_d,

    E_s=e+R^2(t-s)^2
                 +theta sum_(s<r<=t, non-A) q_r(r-s)^2,
    B_s=-R^2(t-s)
                 -theta sum_(s<r<=t, non-A) q_r(r-s),
    C_s=R^2+theta sum_(s<r<=t, non-A) q_r.                (CBT5)

At a filled current interval, add its remaining theta q(1-u) to
C_s only. This is exactly WIC/BCI's fraction family: E_s and B_s
are constant throughout that interval. The covariance is positive
definite because it contains the pullback of the strictly positive
terminal covariance by free kinetic transport.

On the physical clock range, for almost every s,

    dE_s/ds=2 B_s,     dB_s/ds=C_s,     dC_s/ds=0.       (CBT6)

The first two identities hold in their absolutely continuous sense:
the current-atom factors r-s vanish at the relevant endpoints.
The C block has its downward clock jumps, resolved by the filled
intervals. Equivalently the range derivative of S is A S+S A^T,
where A sends (x,v) to (v,0).

Convolution of the original velocity transport gives the flux
v f+B_s grad_x f+C_s grad_v f. The covariance derivative in CBT6
cancels the two added Gaussian derivatives exactly. Thus on the
physical range the observed full phase law has the usual transport
`partial_s f+v.grad_x f`, together with its retained A jump operator.
Integrated full phase entropy has zero contribution from this common
divergence-free transport. This assertion concerns the moving
covariance CBT5; it does not set DLG's fixed-covariance mixed current
to zero.

## CBT3. The base marginal has a real physical current

Let F_t be either terminal weight Z_h(t) or 2-W_t, and denote its
progressive Doob projection by F_s^t. Define the latent weighted base
law and current, conditionally on N_0, by

    rho_F(s)=E[F_t delta_(X_s)|N_0],
    j_F(s)=E[F_t V_s delta_(X_s)|N_0].                    (CBT7)

The exact weak equation is

    partial_s rho_F+div_x j_F=0.                         (CBT8)

Indeed X is continuous of finite variation and dX=V ds. The product
of its smooth test with the martingale F_s^t has no quadratic cross
variation. Its martingale term has zero expectation. This remains
true at A and non-A jumps because position does not jump. In
particular the fixed-terminal BASE family has no actual birth/death
source in s, even though its physical diagonal family does.

Set f_X=gamma_(E_s)*rho_F and J_F=gamma_(E_s)*j_F. Since E'_s=2B_s,

    partial_s f_X=-div_x[J_F-B_s grad_x f_X].             (CBT9)

This current is also the observed full-phase velocity moment:

    J_F-B_s grad_x f_X=integral v f(s,x,v)dv.             (CBT10)

To check the sign, the conditional Gaussian velocity noise at a
given position noise z has mean B_s E_s^(-1)z, equal to
`-B_s grad_x gamma_(E_s)/gamma_(E_s)`.

For old/recent base marginals m_X,n_X, put r_X=n_X/m_X. Their masses
are constant in s. The canonical base relative entropy therefore has
the exact derivative

    dH_X/ds=P_X(s,t),

    P_X(s,t)=integral [J_n-r_X J_m].grad_x log r_X
                   -B_s integral n_X |grad_x log r_X|^2. (CBT11)

Here B_s is the scalar block in CBT5; for matrix blocks replace the
last product by its quadratic form. Because B_s<=0, the displayed
Gaussian base anti-heat contribution is NONNEGATIVE. The first term
is a signed actual posterior-velocity current. No bound on it follows
from CBT4 or from the Stein increment identity.

At fixed e all formulas follow by positive entropy regularization,
moment localization, and Gaussian differentiation. The cap controls
relative Fishers by ordinary Gaussian Fishers, so the current terms
are integrable on a bounded physical strip for the fixed conditional
clock. The resulting identities can then be averaged. They do not
assert a uniform bound as e decreases to zero.

## CBT4. What telescopes and what does not

H_X is constant during every non-A filled interval by BCI, while its
variation on the intervening physical range is exactly CBT11. A jumps
have zero BASE operator: each original state increment has the same
position, and the same position observation is used on both sides.
This also holds for the receiving-minus-incoming current birth term.

Consequently, along a terminal strip [a,t],

    H_phase(t)-H_phase(a)
      =C(t)-C(a)+integral_a^t P_X(s,t)ds.                 (CBT12)

The nonnegative C(a) can be discarded in an upper bound, and C(t) is
paid by CBT4a. The price is the exact physical base current P_X. This
is the chronological change of BCI's subtracted H_X; it has not
disappeared and is not an independent fresh-prior term.

For clarity, let P_A(s,t) denote the FULL finite A entropy production
for the terminal-weighted phase family, with the post-event weights
and current-birth cross term retained as in NAC5. At positive
regularization, the exact chronological partition is

    sum_(non-A bridges in strip) [H(1)-H(0)]
       =C(t)-C(a)+integral_a^t P_X(s,t)ds
                                      -integral_a^t P_A(s,t)ds. (CBT13)

The sum is understood by finite interval truncations followed by the
same regularized weak identity, not by an assumed chronological
successor for dense clock atoms. There is no further source on the
range: the weights in this equation are fixed-terminal Doob weights.

Insert BCI9 only after retaining every term in CBT13. It yields

    (theta/4) integral_(filled strip) F_v doperational_time
      <=C(t)-C(a)+integral P_X ds-integral P_A ds
                           +E_history+E_terminal_Doob.   (CBT14)

Here E_history is the actual sum of
`(C/theta)W_theta(q ell_*)[H_pre-H_X+N]`; it has not been replaced
by a generic logarithmic cap at every atom. NAC pays the non-A
terminal-Doob correction by C K with
K=a_max(1-exp(-(t-a)/h)). But NAC's UPPER bound on A nonbirth
production does not bound `-integral P_A` in CBT14. This is the
sign caveat stated at the start of this note.

## CBT5. Diagonal interpretation and the remaining obligation

At s=t, E=e, B=0 and the latent base currents in CBT11 are those of
the actual physical old/recent pair. Thus P_X(t,t) is its base
relative-entropy transport production. For the physical pair at the
FIXED observation diag(e I,R^2 I), the ordinary conditional-entropy
balance contains

    physical transport production = P_log-P_base,       (CBT15)

where P_log is DLG's mixed phase current and P_base is precisely that
base production. This follows by subtracting the two ordinary entropy
balances. At the terminal diagonal the covariance derivative in CBT6
contributes -P_log to the phase entropy and zero to the base entropy,
which reconciles CBT11--15 without a sign change.

The terminal cap must be interpreted carefully: it bounds the FULL
canonical phase entropy by the same O(1+log(1/h)) constant. Thus one
may instead retain full phase entropy and use directly

    sum_non-A [H(1)-H(0)]
      =H_phase(t)-H_phase(a)-integral_a^t P_A(s,t)ds,

without introducing P_X at all. The base current is a debit specific
to the conditional-entropy SUBTRACTION, not an intrinsically unpaid
terminal edge. For the Gaussian-only WIC argument the principal
remaining terms are the critical incoming-history leverage sum and
the opposite A sign. Neither terminal entropy edge is unbounded at
fixed h after the cap is used. This still does not imply
`P_log <= (C/epsilon)D_h+C/h` or a uniform terminal-diagonal conversion.
The old CEP/NCT free-transport example is consistent:
positivity of conditional entropy and exact Gaussian flux do not
give a favorable sign to this base-transfer term. SDK removes the
bridge-shape error and NAC pays future-birth corrections, but neither
changes the exact base identity CBT11.

Any two-time rectangle that also varies the terminal t must in
addition retain the terminal covariance changes. From CBT5 the base
covariance has continuous derivative 2 R^2(t-s) in t and positive
jumps theta q_t(t-s)^2 at non-A terminal marks. Each such jump is an
actual common Gaussian heat-observation change. The phase and base
relative entropies each decrease under that added observation, but
their DIFFERENCE has no sign from those two separate facts. The
terminal-weight derivatives are separately TSC6 and TSC19. These
changes cannot be suppressed when converting CBT12 to a physical
diagonal estimate.
