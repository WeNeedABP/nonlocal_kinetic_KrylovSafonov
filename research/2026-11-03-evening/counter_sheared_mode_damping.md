# A transport-active sheared Fourier mode obeys the endpoint spatial scale

Date: 3 November 2026. Author: `/root/counterexample`.
Status: written proof; independent audit requested. Abbreviation: SMD.

This tests a genuinely transport-active alternative to the spatially flat
radial peaks in FSO/MPL. Its phase shears in velocity and may rotate or
change speed arbitrarily in time. The exact equation itself forces the
shear rate while the stable floor dissipates the mode. The conclusion
holds for every measurable increment-even row in the original target,
with no reference-action hypothesis. It is a restricted single-mode
theorem, not a proof for arbitrary superpositions or profiles.

## SMD1. Exact statement

Fix `d>=1`, `0<sigma=2s<2`, `0<lambda<=Lambda`, and `kappa>=4 pi`.
Let `m(t)>=0`, `eta(t) in R^d`, and `theta(t) in R` be `C^1` for
`0<t<=1`, and consider the globally bounded-velocity profile

    f(t,x,v)=m(t) cos[kappa x_1+eta(t).v+theta(t)].             (SMD1)

Suppose it is a classical solution of the exact repository equation on
`Q=(0,1] x B_1 x B_1`, with an arbitrary admissible even row and source h.
Write

    M=||f||_(L^infty(D)),     H=||h||_(L^infty(Q)),
    alpha_*=sigma/(1+sigma).

There are positive constants c,C depending only on d,sigma,lambda such
that, at every `0<t<=1`,

    m(t) <= C H kappa^(-alpha_*)
             +M exp[-c kappa^sigma t^(1+sigma)].             (SMD2)

In particular,

    sup_(1/2<=t<=1) m(t) <= C(M+H) kappa^(-alpha_*).          (SMD3)

Thus rapid phase rotation or a moving velocity frequency cannot make a
single coherent sheared mode violate every positive interior spatial
Holder exponent. The endpoint spatial exponent survives in this class
even when its coefficient row depends arbitrarily on the full state and
mark. No claim is made that superpositions inherit the same argument:
the quarter-phase generator cancellation is specific to one mode.

## SMD2. Exact even-row symbol and the forced phase equations

Let q=kappa x_1+eta(t).v+theta(t). Evenness gives the full principal-value
identity

    L_k f(t,x,v)=-m(t) cos(q) Psi_k(t,x,v;eta(t)),
    Psi_k(t,x,v;eta)=integral [1-cos(eta.w)] k(t,x,v,w) nu(dw).

Every mark, including the full tail, is retained. The stable scaling
identity gives

    lambda c_(d,sigma)|eta|^sigma
        <=Psi_k<=Lambda c_(d,sigma)|eta|^sigma,
    c_(d,sigma)=integral [1-cos(w_1)] |w|^(-d-sigma)dw>0.      (SMD4)

No continuity in k is required. The transport and time terms are

    (partial_t+v.grad_x)f
       =m' cos(q)-m[(eta'+kappa e_1).v+theta'] sin(q).         (SMD5)

For each fixed t and each |v|<=1/2, a choice of |x_1|<1/2 reaches any
specified phase, because kappa>=4 pi. The other position coordinates
can be zero. At a maximum phase q=0 modulo 2 pi, (SMD4)--(SMD5) imply

    m'(t)<=-a |eta(t)|^sigma m(t)+H,
    a=lambda c_(d,sigma)>0.                                 (SMD6)

At a quarter phase q=pi/2 modulo 2 pi, the entire centered velocity
second difference is zero at every mark, so L_k f=0 regardless of k.
Evaluating (SMD5) at v=+e_1/2 and v=-e_1/2 gives

    |m(t)[eta_1'(t)+kappa]|<=2H.                             (SMD7)

Evaluation at v=0 also gives |m theta'|<=H. The transverse velocity
components similarly satisfy |m eta_j'|<=2H, j>1, although those bounds
are not needed below.

The source norm is essential, so the preceding point evaluations must
not depend on its arbitrary null-set representative. The two extremal
stable operators of the smooth bounded profile are continuous in the
full variables for each fixed t, and locally continuous in time.
Consequently the equation and its essential source bound imply

    (partial_t+v.grad_x)f-M^+f<=H,
    (partial_t+v.grad_x)f-M^-f>=-H

at every point by continuity. At the maximum and quarter phases these
extremal inequalities give exactly (SMD6)--(SMD7). This also shows that
no state-row regularity was inserted into the argument.

## SMD3. A deterministic frequency-dispersion lemma

Let I be a time interval on which m>=A/2 for some A satisfying

    A>=8H/kappa.                                            (SMD8)

Then (SMD7) gives

    -3kappa/2<=eta_1'<=-kappa/2                              (SMD9)

on that interval. For any [s,t] contained in I, with u=t-s, the set
where |eta_1|<kappa u/8 has length at most u/2: eta_1 decreases with
speed at least kappa/2 and that target interval has length kappa u/4.
Therefore

    integral_s^t |eta(r)|^sigma dr
       >=(u/2)(kappa u/8)^sigma
       =c_sigma kappa^sigma u^(1+sigma).                   (SMD10)

This bound is uniform in the terminal velocity frequency, including
when it crosses zero inside [s,t]. It is the exact deterministic
transport/diffusion uncertainty needed here.

Integrating (SMD6), and using (SMD10) for every trailing subinterval,
gives for all s<t in I

    m(t)<=m(s) exp[-c kappa^sigma(t-s)^(1+sigma)]
                    +C_0 H kappa^(-alpha_*),               (SMD11)

where

    C_0=integral_0^infinity exp[-c u^(1+sigma)]du<infinity.

The source term uses its full Duhamel integral. Replacing it only by
H(t-s) would create an artificial logarithmic loss; the actual integral
has precisely the kinetic endpoint scale kappa^(-sigma/(1+sigma)).

## SMD4. Last-entry argument removes an assumed high-amplitude history

Fix t>0 and put A=m(t). If

    A<=C_1 H kappa^(-alpha_*),
    C_1=max(8,4C_0),

then (SMD2) is immediate. Otherwise, because kappa>=1 and alpha_*<1,
we have (SMD8). Let I be the connected component of {m>A/2} containing
t, extending backward toward zero. If its left endpoint s is positive,
then continuity gives m(s)=A/2. Applying (SMD11) from s to t yields

    A<=A/2+C_0 H kappa^(-alpha_*)<3A/4,

a contradiction. Hence the component reaches the initial time zero.
For every 0<epsilon<t, (SMD11) and m(epsilon)<=M give

    A<=M exp[-c kappa^sigma(t-epsilon)^(1+sigma)]
                     +C_0 H kappa^(-alpha_*).

Let epsilon decrease to zero. No continuity of the original solution at
t=0 is required, only the original bounded-data norm. This proves (SMD2).
The case H=0 follows by the same argument, with every positive A above
the zero threshold. Equation (SMD3) follows since an exponential in
kappa^sigma is bounded by a constant times kappa^(-alpha_*) for
kappa>=4 pi.

For fixed t,v and two positions,

    |f(t,x,v)-f(t,x',v)|
          <=min(2m(t), m(t) kappa |x-x'|).

Interpolating this elementary bound with (SMD3) yields a uniform
spatial C^(alpha_*) seminorm for these modes on the stated interior
time strip. This does not require differentiating the row.

## SMD5. Relevance and remaining limitation

FSO/MPL identified the negative generator at a nearly constant radial
velocity peak. SMD instead permits an active transport term throughout
most phases. The equation cannot hide that term: at quarter phases
evenness kills the collision term exactly, forcing eta_1' approximately
-kappa whenever the mode amplitude exceeds the source floor. At peak
phases the same full row supplies a strictly positive stable damping
symbol. Their combination pays the spatial scale.

A counterexample using a sheared wave therefore must involve a
multimode or nonseparable profile that destroys this simultaneous
quarter-phase/peak control. The bound does not extend by linear
superposition when the one coefficient row may depend on the entire
profile. The exact unrestricted target remains unresolved.

## Verification scope

All calculations are elementary and written above. No external source
or remembered regularity theorem is load-bearing. The full exact target
and the inherited homogeneous-profile restrictions were checked before
using this as a counterexample diagnostic. Independent review is pending.
