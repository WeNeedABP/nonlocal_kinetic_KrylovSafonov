# PND35 — A physical-velocity normal carrier and saddle regularity of envelope means

20 November 2026. Author: `/root/envelope`.
**Written auxiliary theorem; independent review requested.**
The target remains open.

Inputs: ECR35 v2 `932eab201fe6a245074b3dbfcb6f5496917ce173`;
SRD35 `bb6255911310755104b0321499c154c5bac368fb`;
AFG35 `602c3d11b684f5c9049330d91a6fb6fc09c538ad`.
The result below pays a carrier with ordinary Lebesgue measure in physical
source velocity v and spatial normal p. Its selected spatial point is an
ENVELOPE mean, possibly in a filled convex face. Original PDE values are
always evaluated at a displayed barycentric distribution of genuine
original contacts, not silently at that mean.

## 1. Setup and the one extra local bound

Use the signed-field hypotheses of SRD, with a fixed c>0 and fixed transported
Qbar on a finite time interval. Write

    q=c qbar,       g=q+Rhat,
    Gamma=conv(g),  K=Gamma-q,       W_original=R-K>=0.      (P1)

The original lower log-power tail and the legal continuous minorant Rhat
are retained. The original row is increment-even and lies in [lambda,Lambda].
At every genuine contact used below assume the original classical source

    |Y R-L_k R|<=epsilon.                                 (P2)

All original receiving values in L_k and W_original remain unchanged.
As in ECR/SRD, a merely essential source bound needs its paid contact-safe
classical passage before P2 is applied to a singular contact selection.

Besides SRD's global lower bound, assume Gamma has a structural upper bound
on every declared compact phase set and on a slightly larger time interval.
For the fixed calculation, only finitely many nested compact sets are
needed. Constants can depend on c and those sets.

This is available for the literal native raw envelopes on fixed positive-age
compacts from RCH/NIC. Here is the precise comparison. Suppose

    R=F-b_alpha,       F>=0,       b_alpha>=-C_b,
    psi_alpha=(1-exp(-alpha F/2))/alpha.

Let phi=conv((c/2)qbar+psihat_alpha), with its original exponential contacts
legal and their F values bounded by M on the required sender compact.
The exact elementary inequality

    0<=F-2psi_alpha<=alpha F^2/4

and a barycentric active representation of phi give

    Gamma(t,z)<=2phi(t,z)+C_b+alpha M^2/4.                 (P3)

Indeed test the raw convex envelope with those same original contacts;
Rhat<=R is sufficient there. RCH supplies the local upper bound for phi,
and NIC supplies the individual-contact bound M. This comparison preserves
the nonzero source of the positive exponential construction: it is used
only to establish a local upper bound, not to remove that source from an
equation. The subsequent PDE is the literal raw equation P2.

SRD's explicit radial convex minorant gives the global lower bound for
Gamma. Together with P3 it yields structural phase slope bounds for Gamma
on nested compacts by ordinary convexity.

## 2. Partial spatial dual and compact original active representations

Define, with p in R^d a SPATIAL normal and v a PHYSICAL velocity,

    G(t,p,v)=sup_x[p dot x-Gamma(t,x,v)].                  (P4)

The global quadratic-minus-log lower bound makes this supremum attained.
On every declared compact (t,p,v) patch, all maximizing x lie in one
structural compact: a lower bound for G comes by testing x=0 and using
the local upper bound for Gamma(0,v); the coercive lower bound for Gamma
then excludes large |x|.

The partial dual has two different convexities:

    G is convex in p,
    G is concave in v.                                   (P5)

The first is immediate from the supremum of affine functions. For the
second, H=-G=inf_x[Gamma(t,x,v)-p dot x] is convex in v: use near-minimizers
x_0,x_1 and joint convexity of Gamma at their convex combination.
Local upper/lower bounds then give structural local Lipschitz bounds in
both p and v.

At almost every (t,p,v), G is differentiable in its phase parameters, and

    x(t,p,v)=grad_p G(t,p,v),
    p_v(t,p,v)=-grad_v G(t,p,v).                           (P6)

The first formula makes the maximizing x unique. Convex optimality for H
shows that the full normal (p,p_v) supports Gamma at z=(x,v). Equivalently,
for every (x',v'),

    Gamma(t,x',v')>=Gamma(t,x,v)
                                  +p dot(x'-x)+p_v dot(v'-v). (P7)

The compact slope bounds on H=-G give a structural bound for p_v on a
smaller physical-velocity patch. The complete support normal is therefore
in a compact set.

At z choose an attained finite active representation

    z=sum_l theta_l a_l,       sum_l theta_l=1,
    Gamma(t,z)=sum_l theta_l g(t,a_l),       theta_l>=0.    (P8)

There are at most 2d+1 contacts. Every positive-weight a_l is a genuine
original contact to the affine support in P7. Since that full normal is
bounded, SRD's coercivity argument localizes ALL such contacts in one
structural compact, independently of their weights. The legal source
region is enlarged before selecting the classical stage.

The compact active graph permits a Borel choice of the finite tuples.
At zero weights the associated points can be assigned arbitrary values.
No canonical ordering is needed for any sum in this note.

## 3. Exact kinetic source on the physical (p,v) carrier

The key formula avoids an unproved time trace of Gamma at the selected mean.
The partial dual has the equivalent representation

    G(t,p,v)=sup [
       p dot(sum_l theta_l x_l)
           -sum_l theta_l(q(t,a_l)+Rhat(t,a_l)) ],

    where sum_l theta_l v_l=v.                            (P9)

The finite active tuples in P8 attain this supremum. Locally their compact
range gives time Lipschitz regularity at each fixed classical stage.
At a point where G_t exists, hold ANY active tuple, its weights, and its
physical points fixed while changing time. The constraint on mean velocity
does not depend on time. Its objective is a lower competitor for G at both
nearby times, so the two one-sided difference quotients give

    G_t=-sum_l theta_l(q_t+R_t)(t,a_l).                   (P10)

This is an exact Danskin formula for the finite active representation.
It uses original R near the legal contacts.

At each a_l the first-order condition is

    grad_z(q+R)(t,a_l)=(p,p_v).                            (P11)

Since Yq=0 and the mean velocity is v, P10–P11 give

    G_t-v dot p=-sum_l theta_l YR(t,a_l).                 (P12)

No derivative of the weights or contact points is taken, and no original
source is evaluated at the barycenter.

At each original contact define its actual-row full integrals

    P_l=(1/2)integral(delta_w^2 K(t,a_l))_+ k_l(w)nu(dw),
    N_l=(1/2)integral(delta_w^2 K(t,a_l))_- k_l(w)nu(dw),
    D_l=integral(R-K)(t,x_l,v_l+w) k_l(w)nu(dw)>=0.        (P13)

All are finite by the same local support/Taylor and full-tail arguments as
SRD. Their exact source identity is

    YR(t,a_l)=P_l-N_l+D_l+s_l,       |s_l|<=epsilon.        (P14)

On the declared compact normal/contact range, SRD's radial lower bound and
the contact upper bound imply N_l<=C_N structurally. This estimate includes
every original receiving tail. Therefore P12 gives

    G_t-v dot p +sum_l theta_l(P_l+D_l)
                           <=C_N+epsilon.                (P15)

For any nonnegative smooth compact test eta(t,p,v), integrate in ORDINARY
dt dp dv:

    integral eta sum_l theta_l(P_l+D_l)
       <=(C_N+epsilon)integral eta
                       +integral eta v dot p+integral G eta_t
       <=C_eta.                                          (P16)

Thus P16 is a proved original-contact curvature/receiver budget on the new
physical-velocity normal carrier. It is obtained directly, rather than
changing variables from the full-normal carrier of DKN or SRD.

Every finite-stage identity is at a.e. ordinary (t,p,v), where the local
Lipschitz partial dual is differentiable. This is the carrier on which
its calculus is needed.

## 4. A paid bounded-mark spatial receiving gap for the envelope mean

At the mean spatial maximizer x=grad_p G, define

    W_G(t,p,v;w)
       =G(t,p,v+w)-p dot x+Gamma(t,x,v+w)>=0.              (P17)

This is the genuine spatial Legendre loss for the obstacle -Gamma, with
the spatial normal sign reversed relative to AFG's convention.
It is an ENVELOPE receiving loss. It is not R(t,x,v+w)-K(t,x,v+w) at
the mean x, which need not be an original contact.

Concavity of G in physical v gives

    W_G(w)+W_G(-w)
       =delta_w^2 G(t,p,v)+delta_w^2 Gamma(t,x,v)
       <=delta_w^2 Gamma(t,x,v).                         (P18)

Joint convexity of Gamma and the active representation P8 give

    delta_w^2 Gamma(t,x,v)
       <=sum_l theta_l delta_w^2 Gamma(t,a_l)
       <=sum_l theta_l(delta_w^2 K(t,a_l))_+
                                      +c w^T Qbar_vv(t)w. (P19)

For every FIXED finite mark radius r0, integrate over |w|<r0. The actual
row lower bound at the original contacts then yields

    integral_(|w|<r0) W_G(t,p,v;w)nu(dw)
       <=lambda^(-1)sum_l theta_l P_l
                         +C c||Qbar_vv|| r0^(2-sigma).     (P20)

Combining P16 and P20 pays precisely the physical-carrier bounded-mark
budget needed by AFG for the spatial ENVELOPE mean x(t,p,v). No Jacobian
or density of the original contact pushforward has been assumed.

The finite mark radius is essential. Gamma contains a genuine quadratic,
so applying the full stable generator directly to Gamma or to the
quadratic-growth partial dual G would generally diverge. P13–P16 retain
the original full-tail operators; P20 only uses the stated bounded marks.

## 5. Convex-concave structure gives a stronger H1 velocity estimate

There is additional regularity beyond AFG's generic fractional estimate.

**Saddle lemma.** Let u(p,v) be locally bounded, convex in p and concave in v
on a product domain. On every smaller product domain,

    D_(p_i v_j) u belongs to L2,                          (P21)

with a bound depending only on the local slope bounds and the domain margins.

Here is a direct proof. First smooth u by a compact product convolution,
which preserves both convexities and the local slope bounds. Write

    a=u_(p_i),  b=u_(v_j),  h=u_(p_i v_j),
    A=u_(p_i p_i)>=0,       C=u_(v_j v_j)<=0.

For a smooth compact cutoff eta, integration by parts gives the exact identity

    integral eta^2(h^2-A C)
      =-integral (eta^2)_(v_j) a h
       -integral (eta^2)_(p_i) b h
       -integral (eta^2)_(p_i v_j) a b.                   (P22)

For verification use
h^2-AC=partial_(v_j)(a h)-partial_(p_i)(a C), integrate,
and integrate the second resulting term once more in v_j.

The product -AC is nonnegative. If |a|,|b|<=L, Cauchy--Schwarz/Young on
the first two terms gives

    (1/2)integral eta^2 h^2+integral eta^2 A(-C)
      <=C L^2 integral[
            |grad eta|^2+|eta D^2 eta|].                 (P23)

All cutoff terms are on a fixed slightly larger domain. The bound is
independent of the smoothing scale. Weak L2 compactness identifies the
distributional mixed derivative of the original u, proving P21.
The positive products A_epsilon(-C_epsilon) also have bounded local mass
along this regularization; no canonical product of singular Hessian
measures is asserted without a separate limit argument.

Apply the saddle lemma to G(t,.,.) for almost every t and integrate the
uniform estimate over the compact time interval. Since x=grad_p G,

    grad_v x belongs to L2_loc(dt dp dv).                 (P24)

The constants are structural on the declared fixed-c, fixed-domain scope.
This is ordinary H1 regularity in PHYSICAL velocity of the envelope's
spatial MEAN contact map. It is independent of the fractional order because
it comes from the convex-concave geometry; the original nonlocal PDE pays
the separate P16/P20 receiving resources.

AFG's model |p-v| is convex, rather than concave, in v and therefore does
not contradict P24. Jumps of the p-gradient across a genuinely moving
v-interface are excluded by P24 at this mean-map level. Jumps across
normal hypersurfaces independent of v remain possible.

## 6. A bounded-tail parabolic interpretation with every quadratic cost paid

For clarity, take the transported diagonal form

    q(t,x,v)=(c/2)[|x-tv|^2/R_x^2+|v|^2/R_v^2].

The partial dual of q alone is

    G0(t,p,v)=R_x^2|p|^2/(2c)+t p dot v
                                      -c|v|^2/(2R_v^2).   (P25)

Put Gbar=G-G0. With SRD's compact-cutoff minorant Rhat (or another
declared minorant with global phase growth of an order below sigma),
Gbar has integrable velocity tails at every fixed classical stage.
The upper bound follows by optimizing the logarithmic lower bound for K
against the spatial quadratic; the lower bound follows by testing the
quadratic's spatial center, where the minorant has the declared sub-sigma
phase growth. Merely assuming separate receiving-fiber tail integrability
for an arbitrary global continuous R would not justify that moving-center
tail claim. In either construction the local exact source identity is

    Gbar_t=G_t-v dot p=-sum_l theta_l YR(t,a_l).           (P26)

This formula displays the kinetic term explicitly. The mean position is

    x=t v+(R_x^2/c)p+grad_p Gbar,
    partial_t x=v-partial_p(sum_l theta_l YR(t,a_l))       (P27)

in distributions. The last derivative is not estimated here.

For bounded marks, the exact paired receiver identity is

    W_G(w)+W_G(-w)
       =delta_w^2 Gbar(t,p,v)+delta_w^2 K(t,x,v)
                                      +c t^2|w|^2/R_x^2. (P28)

Its quadratic last term is a real kinetic rotation cost. It is finite on
|w|<r0 and generally nonintegrable over all stable marks. Thus a
constant-row truncated parabolic inequality for Gbar can be obtained from
the full envelope source comparison only after retaining its actual outer
K tail and charging this bounded-mark quadratic term. Writing an
untruncated L G or L Gamma and canceling two divergent quadratic integrals
would not be legitimate.

P26 is the exact full-original-source identity already needed for the
present result. No signed outer-tail cancellation is used in P15–P24.

## 7. The remaining original-contact obligation

PND pays a genuine physical-velocity normal carrier and proves H1_v
regularity of its spatial mean map. This removes the carrier substitution
that would otherwise be needed to invoke AFG.

The mean can lie in a filled face of Gamma. Its active original contacts
a_l all belong to the SAME original field, but can have different spatial
positions and velocities. Their full source and receiving losses are paid
in P16; those resources have not been transferred to the mean as an
original raw-height bound. In particular R(t,x(t,p,v),v) need not be
structurally bounded merely because Gamma and G are.

For two complementary native fields, two mean maps may intersect while
their underlying genuine original contact sets remain separated. P24
alone does not turn such an intersection into native communication.
The next concrete obligation is to control this filled-face spatial
variance or to derive an actual original-contact measure current using
P12–P20 and the full source, with all singular face contributions paid.
No Holder exponent is asserted.
