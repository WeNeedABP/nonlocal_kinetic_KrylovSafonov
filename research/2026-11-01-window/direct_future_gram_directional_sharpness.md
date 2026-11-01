# The exact future stable Gram still permits a sharp inverse-lag debt

Date: 2026-11-01. Author: `/root/direct_route`.
Status: complete bounded-color countertest, independently reconstructed
from the clock scaling. It concerns a uniform directional comparison,
not the kinetic target or the special old/recent source weights.

This strengthens `root_directional_loss_countertest.md` by retaining the
actual random future stable-clock Gram and its label. The inverse-lag
upper estimate investigated in `direct_future_gram_*.md` is therefore
of the sharp order for arbitrary incoming finite pairs.

## FGS1. Clock, observations, and finite probability priors

Fix 0<alpha<1, constants c>0, kappa>0, an upper selected-clock cutoff
Q0 in (0,infinity] and a fixed rational probability density p_R on R.
Work in one velocity and one position dimension. For lag ell>0 let
N be a Poisson random measure on (0,ell) times (0,Q0) with intensity

    kappa dr dq/q^(1+alpha).

The future Gaussian covariance, conditional on this entire clock, is

    Gamma_ell=sum_(r,q in N) q (-r,1)(-r,1)^T.          (FGS1)

A fixed positive Gaussian temperature is absorbed in kappa and/or q;
retaining it explicitly changes only constants. The sums of small q
marks are finite almost surely because alpha<1; marks larger than one
have finite count. Hence Gamma_ell is a finite matrix almost surely,
also when Q0=infinity.

Set

    b_ell=ell^(1/(2alpha)),
    a_ell=ell b_ell=ell^(1+1/(2alpha)).

Take the latent old probability measure

    mu_ell=(delta_(-a_ell)+delta_(a_ell))/2 in x,
                        times delta_0 in v,

and let nu_ell be its right-hand half. Conditional on the future clock,
observe these through the COMMON kernel

    K_(ell,omega)=gamma_(c a_ell²)(x) p_R(v)
                                      * Gaussian_(Gamma_ell)(x,v).

Put m_(ell,omega)=K*mu_ell, n_(ell,omega)=m_(ell,omega)+K*nu_ell.
Then masses are exactly 1 and 3/2, and the ratio lies in [1,2] for
every clock and every ell. The latent color is fixed before the clock;
there is no q-dependent recent-source response in this construction.
The specified conditional covariance is exactly the future clock's
Gram, not a deterministic surrogate or an independent replacement.

Use either H(m,n)=integral n²/m or H(m,n)=integral n log(n/m).

## FGS2. Uniform bound for the current vertical heat budget

Because p_R is the last common velocity convolution factor, positivity
and differentiation before all other convolutions give

    |partial_v m|<=C_R m,    |partial_v n|<=C_R n.

The ratio r=n/m is therefore globally Lipschitz in v with a bound
depending only on R, since 1<=r<=2. For current vertical heat direction
e_0=(0,1), the quadratic direct-energy identity yields

    0<=L_q^(e_0)<=J_q^(e_0)<=min(C_R q,1).              (FGS2)

For the logarithmic perspective its second derivative 1/r is bounded
on [1,2], so the same estimate holds up to a fixed constant. Integrating
against q^(-1-alpha)dq proves a uniform bound even for all q>0. In
particular for each fixed Q<infinity,

    sup_ell E_omega integral_0^Q L_q^(e_0)(m,n)
                                      dq/q^(1+alpha)<infinity. (FGS3)

This proof is uniform over the future covariance, spatial blur, and
latent atomic spacing. It does not pretend the vertical loss is exactly
zero after the correlated future observation has been added.

## FGS3. Exact stable scaling and convergence of the observed pair

Rescale r=ell u and q=b_ell² z. Because ell b_ell^(-2alpha)=1, the
clock intensity becomes exactly kappa du dz/z^(1+alpha). On a common
clock N_1 over 0<u<1, 0<z<infinity, let

    Sigma_A=sum_(u,z in N_1; z<A) z (-u,1)(-u,1)^T.

Then the distributional identity, including its retained clock label, is

    Gamma_ell=D_ell Sigma_(Q0/b_ell²) D_ell,
    D_ell=diag(a_ell,b_ell).                            (FGS4)

For Q0=infinity the inner matrix already is Sigma_infinity. For finite
Q0, Sigma_(Q0/b_ell²) increases to that finite matrix almost surely as
ell decreases to zero. Indeed the full unit-time clock has almost surely
finite largest mark, so on each such clock the matrices are eventually
identical to Sigma_infinity.

Apply the position coordinate change x=a_ell y. Conditional on a fixed
unit clock and for sufficiently small ell, the rescaled observation can
be written

    y=S+sqrt(c)Z_x+A,       v=V_R+b_ell B,

where S is the latent sign, V_R has density p_R, and (A,B) is a centered
Gaussian of covariance Sigma_infinity, all independent except the
allowed correlation between A and B. Therefore the observed old/new
pair converges in total variation to

    [two-point spatial pair at -1,+1 observed by variance
       c+(Sigma_infinity)_(xx)] times p_R(v).           (FGS5)

To verify total variation without a covariance lower bound, its error
is bounded by E||p_R(.-b_ell B)-p_R||_1, conditional on the clock.
This tends to zero by translation continuity in L1 and is bounded by
two. The spatial Gaussian factor integrates to one in that estimate.
The same argument applies to the colored submeasure and hence to n.

## FGS4. Terminal tilted heat has order at least 1/ell

Let e_ell=(-ell,1), and add heat of variance q=b_ell² t in that direction.
In the rescaled coordinates its additional displacement is

    (-sqrt(t)Z, b_ell sqrt(t)Z).

For every fixed t>0, the preceding total-variation argument now gives
the same product limit as FGS5 with its spatial variance increased by
t. Write H_s for the entropy of the unit-separated two-point pair with
colors 1 and 2, observed by a spatial Gaussian of variance s>0. The
perspective is Lipschitz in the pair of L1 norms on m<=n<=2m, because
both first derivatives are bounded on this cone. Entropy is invariant
under the x-coordinate change. Thus, conditionally on almost every
unit clock,

    L_(b_ell²t)^(e_ell)(m_(ell,omega),n_(ell,omega))
       -> H_(c+Sigma_xx)-H_(c+Sigma_xx+t)>0.             (FGS6)

The strict inequality follows from strict Jensen: the posterior color
of two distinct latent atoms is nonconstant at every finite positive
spatial variance, and an additional nondegenerate Gaussian has an
everywhere positive conditional kernel. Sigma_xx is finite almost
surely. The entropy losses are nonnegative and uniformly bounded by a
constant on this fixed mass/ratio cone, so their clock expectations
also converge.

For any fixed terminal upper cutoff Q>0, the interval
[b_ell²,2b_ell²] lies below Q for all sufficiently small ell. Restrict
the clock integral to that interval and substitute q=b_ell²t. Since
b_ell^(-2alpha)=ell^(-1), Fatou or bounded convergence gives

    liminf_(ell->0) ell E_omega integral_0^Q
                       L_q^(e_ell)(m,n) dq/q^(1+alpha)
      >= E_omega integral_1^2
          [H_(c+Sigma_xx)-H_(c+Sigma_xx+t)] dt/t^(1+alpha)
      >0.                                               (FGS7)

All incoming pairs are finite positive observed pairs with ratio in
[1,2]; the complete actual selected future-clock covariance is retained;
and the extra terminal integral has a fixed finite upper cutoff.
Equations FGS3 and FGS7 rule out a lag-uniform comparison of averaged
terminal tilted loss by a fixed multiple of current vertical loss plus
a fixed mass-only debt, even under this exact future-Gram constraint.

## FGS5. Scope: what this does and does not rule out

The prior is permitted to vary with ell. This proves sharp inverse-lag
order for an arbitrary-prior pointwise-in-lag bound; it does NOT assert
that one fixed physical law or one fixed pair saturates 1/ell at every
lag, nor that its integrated diagonal cost actually diverges.

The bounded terminal color can be carried as a fixed initial latent
label through an additive kinetic law, so no anticipative terminal
weight is needed. However this is not the special old/recent pair with
its specified physical source, and no claim identifies it with that
pair at a fixed positive interior time. A valid temporal argument may
still exploit the same-law evolution of that specific pair, a signed
triangular cancellation, or source weights that make an inverse-lag
debt integrable. The future covariance by itself supplies none of those
additional properties.
