# A bounded mass–momentum Hilbert correction and its exact pressure defect

Date: 2026-10-25. Author: /root. Status: auxiliary candidate, separate
review requested. This addresses the variable-mean term isolated by HSR.
It is not a proof of the signed entropy bound or of the original target.

## MMP1. Exact moment subsystem in Lagrangian mass coordinates

Consider a smooth positive forward-law phase density f(t,x,v) on a spatial
circle of length L, with finite velocity second moment. This is an adjoint
law density, not a backward solution of the target equation. Suppose its
velocity generator has even bounded jumps, no drift, total mass conservation,
and a uniform bound on its predictable quadratic-variation rate (as for
the target's kernels retained at a fixed finite jump radius).
Arbitrary state dependence is permitted. Thus collisions preserve velocity
mass and momentum, although they need not preserve kinetic energy.

Let m=int f dv, j=int vf dv, b=j/m and
S=m^(-1)int(v-b)^2 f dv. Its exact first two moment equations are

    m_t+j_x=0,       j_t+[m(b^2+S)]_x=0.                  (MMP1.1)

These equations also hold after spatial convolution of an actual law.
They use only the bounded-jump martingale property and finite second
moments; no pair symmetry or regularity of the kernel is needed.

Choose the mass label a on a circle of length M=int m dx, with
X_a=q=1/m and X_t=b along the moving coordinate. The circle lift has
X(a+M)=X(a)+L. Then

    q_tau=b_a,       b_tau=-partial_a p,       p=S/q=mS.  (MMP1.2)

The first equation follows by commuting X derivatives. For the second,
the material acceleration from (MMP1.1) is
b_t+b b_x=-(1/m)(mS)_x=-(mS)_a. In particular no instantaneous collision
term appears in q or b. These are exact identities for the full moment
evolution, not a pressure closure or an assertion that S is constant.

## MMP2. Bounded endpoint without a lower density bound

Let H be the periodic Hilbert transform in a, with symbol
-i sign(n), and let chi(q)=log(1+q). Define

    J(t)=<b,H chi(q)>_(L2(da)).                            (MMP2.1)

Since H is an L2 contraction and log(1+r)^2<=C r for all r>=0,

    |J(t)|<=C [L int b^2 da]^(1/2)
           <=C [L int int v^2 f(t,x,v) dv dx]^(1/2).      (MMP2.2)

The constant is absolute and independent of lower bounds for m.
The inequality for chi follows from its ratio to r tending to zero
both at zero and infinity and boundedness on compact subintervals.
Also int q da=L exactly. This is why log(1+q), rather than q itself,
has a moment-paid endpoint even when q is only integrable.

For actual bounded-jump martingale velocities the second moment is
bounded on every fixed finite interval by its initial value plus the
uniform quadratic-variation rate times the interval length. Spatial
convolution preserves that total moment. Thus (MMP2.2) is uniform in
the spatial smoothing radius under those assumptions.

## MMP3. Exact derivative and the unremoved commutator

For smooth positive data, use (MMP1.2), H partial_a=|D_a|, and integration
by parts on the circle to obtain

    J_tau=<p,|D_a| chi(q)> + <b,H[c(q)b_a]>,
    c(q)=chi'(q)=1/(1+q).                                (MMP3.1)

The collision part is zero because J depends only on mass and momentum.
At spatially constant q=q0, this reduces exactly to

    J_tau=(1/(1+q0))<b,|D_a|b> >= 0.                    (MMP3.2)

Thus -J supplies a favorable mean-velocity half-derivative at precisely
the constant-mass configurations producing HSR3's opposite Hilbert sign.
Its endpoint does not demand an unproved density entropy.

For variable q, neither term may be dropped. One exact operator form is

    <b,H(c b_a)>
       =<b,|D_a|(c b)> + (1/2)<b,[c_a,H]b>,             (MMP3.3)

where [c_a,H]=c_a H-H c_a. To verify it, first write
H(c b_a)=|D_a|(c b)-H(c_a b). Since H is skew-adjoint,
<b,H(c_a b)>=-(1/2)<b,[c_a,H]b>. This proves the identity.
All derivatives are mass-coordinate derivatives.

The second term is a genuine variable-coefficient commutator. A positive
weight c alone does not justify replacing the left side by a positive
quadratic form. Likewise p=S/q is not a decreasing function of q unless
additional control of S is available. Formula (MMP3.1), rather than an
unsigned estimate obtained by deleting these terms, is the output.

## MMP4. Exact match to the Gaussian mean-sign test, and its cost

For the HSR3 family pi_a=N(b(a),S) at constant m0=1/q0, the positive
two-copy MHP transport is

    m0 S int int W(a-c)[G(0)-G(b(a)-b(c))] da dc,

where G(z)=(sigma-1)E|z+Z|^(sigma-2), Z~N(0,2S).
Smoothness and scaling imply

    0<=G(0)-G(z)<=C_sigma S^((sigma-4)/2) z^2.            (MMP4.1)

Indeed G(z)=S^((sigma-2)/2)G_1(z/sqrt(S)), G_1 has bounded second
derivative, and G_1'(0)=0. The second derivative is bounded by
convolving the locally integrable power with the Gaussian second
derivative; it is bounded near zero and decays at infinity.

Hence HSR3 is bounded above by

    C_sigma m0 S^((sigma-2)/2) <b,|D_a|b>.                (MMP4.2)

Combined with (MMP3.2), a sufficiently large multiple of -J cancels
this specific positive mean term if S is bounded below. The required
coefficient scales as m0(1+q0)S^((sigma-2)/2), which diverges as S->0.
Thus this is not yet a uniform correction in the low-dispersion regime
that matters for concentration. A variable-spread weight would create
new pressure and collision derivatives and must be analyzed explicitly.

## Scope and next action

MMP is a bounded candidate correction with a collision-free exact
derivative in the smooth mass-conserving periodic bounded-jump setting.
It identifies a real repair mechanism for HSR3 and its precise costs:
the variable-density commutator, the pressure pairing, and the singular
low-spread coefficient. It adds no assumptions to the original target
and establishes no rough-law transport bound.

Next: combine a Gaussian-feature or many-copy spread weight with J,
retaining its induced collision term and the two defects in MMP3.
Alternatively prove an integrated bound of those defects from an
already controlled actual-law quantity. Whole-space endpoints, killing,
and mass-label boundary terms are separate interfaces.

