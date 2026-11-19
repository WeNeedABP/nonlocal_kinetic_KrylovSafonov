# Original-selector freezing with source-weighted action and no height modification

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **OSF32**, version 1.
Status: auxiliary comparison for the ORIGINAL actual union selector,
written for independent audit. The range is sigma<2/3. No native
communication closure is claimed.

## 1. Scope and exact dependencies

SFL32, blob `f7d6044431f514ea99f848cbda509ac691efa745`, gives a global
height-modified comparison; its independent audit is
`f7e7520617a1d1e44ec9a3039911f9477427c145`. This note removes that height
modification by a source-weighted full-action estimate. The actual law
still uses the original q_U before its honest original-domain exit and
midpoint continuation afterward. A temporary height stop is used only
to justify a likelihood, then removed with its actual source bound.

The envelope, selector and scalar source are those of UGL32
`5c721217102b734b832735f360707121a55f0c78`, FSR32
`e902634da45d332d37d2bb5cf6a71edfc9b4d89a`, and ZBU32
`13364903477669cc33c67f721b252a011b191c57`. The consistent Markov,
position-independent reference uses the already audited NDF theorem,
`0f184cb691962419934f90accfa723bed27e1a36`. No velocity or phase density
is used. All these complete sources and their matching reviews were
read for the present work.

Fix the metric and selector parameters with

    0<sigma<2/3,      sigma<kappa<1-sigma/2,
    beta=1-kappa,    eta=2beta-sigma>0,
    0<theta<theta_*:=sigma eta/(2beta+sigma),
    gamma=(sigma+theta)/(2beta),
    k_kin=(1+sigma)/sigma.                             (OSF1)

Then `0<gamma<1` and

    p_theta:=theta/(1-gamma)<sigma.                   (OSF2)

Write C_Q for constants depending on the fixed metric, epsilon, kappa,
theta and structural tuple, but not on the native exponent, classical
stage, height cutoff or small elapsed time. The full selector is

    q_U=m-(Lambda/2) a_w/sqrt(a_w^2+s_w^2),
    a_w=delta_w^2U,   s_w=epsilon min(|w|^kappa,1).

The original conditional source law has rate a>=0 and birth mean b0,
so, until its honest original-domain exit tau,

    E U(t wedge tau,Z_(t wedge tau))<=B_t:=b0+a t.      (OSF3)

The full original-contact curvature and receiving-gap costs remain in
that ledger. Here a includes the explicit FSR regularizer source
`C epsilon[1/(kappa-sigma)+1/sigma]`; it is not assumed uniform when
those parameters vary. ZBU gives b0->0 in its stated limit order and
a bounded at each fixed selector choice.

## 2. A spatial rate bound that vanishes with the actual height

Let z=(x,v), z'=(x+xi,v) at the same time, and `d_x=|xi|<=1`. Then

    int |q_U(t,z',w)-q_U(t,z,w)|^2 nu(dw)
        <=C_Q[U(t,z)^gamma d_x^theta+d_x^sigma].        (OSF4)

Ellipticity converts (OSF4) into the same upper bound for either
directional rate relative entropy and for the square-root rate
difference. Every physical mark, including |w|>1, is retained.

### Small marks

Set `r=|w|<=1` and u=U(t,z). The square-root metric Lipschitz estimate
gives, with fixed metric constants,

    |a_w|+|a_w'|<=C_Q[(sqrt(u)+d_x)r+r^2],
    |a_w'-a_w|<=C_Q[d_x sqrt(u)+d_x r+d_x^2].          (OSF5)

The selector function `a/sqrt(a^2+s^2)` is bounded by one, bounded by
|a|/s, and has derivative at most 1/s. If r<=d_x, use the first bound
in (OSF5), noting r^2<=d_x r. If r>=d_x, use its second bound, noting
d_x^2<=d_x r. This yields

    |q_U(z',w)-q_U(z,w)|
       <=C_Q{min(1,sqrt(u) min(r^beta,d_x r^(-kappa)))
                         +min(1,d_x r^beta)}.          (OSF6)

Thus its squared radial integral is bounded by a constant times

    I(u,d_x)+d_x^2,
    I(u,d)=int_0^1 min(1,u min(r^(2beta),d^2r^(-2kappa)))
                                                   r^(-1-sigma)dr.

Splitting at r=d and ignoring the cap gives

    I(u,d)<=C u d^eta.

Ignoring the spatial minimum instead, and splitting the remaining
capped integral at `u^(-1/(2beta))` when u>=1, gives

    I(u,d)<=C u^[sigma/(2beta)].

For u<=1 the uncapped bound C u is smaller than this last bound.
Interpolating the two displayed estimates with exponent theta/eta
therefore proves

    I(u,d)<=C u^gamma d^theta.                        (OSF7)

The exponent is exactly
`sigma/(2beta)+(1-sigma/(2beta))theta/eta
 =(sigma+theta)/(2beta)`. This computation is also valid at u=0
by continuity; its source-weighted term then vanishes. Since d<=1
and sigma<2, the remaining d^2 is at most d^sigma.

### Full outer tail

For r>1, the same global square-root estimate, applied to all three
terms in a_w, gives

    |a_w'-a_w|<=C_Q d_x(sqrt(u)+r).

The regularizer is epsilon on these marks, and the selector is capped.
Splitting the two contributions and retaining the stable radial tail,

    int_(|w|>1)|q_U(z',w)-q_U(z,w)|^2nu(dw)
       <=C_Q[min(1,u d_x^2)+d_x^sigma].                (OSF8)

The first term is at most `u^gamma d_x^(2gamma)` and then at most
`u^gamma d_x^theta`, since 2gamma>theta and d_x<=1. This completes
(OSF4). In particular the estimate has U^gamma, not (1+U)^gamma.
That distinction produces the zero-birth gain below.

## 3. The exact frozen reference exists at each fixed classical stage

Start a block at time s and phase `(x0,v0)`. Its reference is the full
position-independent velocity row

    q_ref(t,v,w)=q_U(t,x0+(t-s)v0,v,w).                (OSF9)

No height modification is made in (OSF9). At one fixed classical stage,
U is finite and continuous and has the stated subcritical growth.
On each compact phase set, FSR's full square action of q_U to the
midpoint is bounded, since U is bounded there. The same holds for
q_ref on compact time-velocity sets.

This local action suffices for a conservative, unique reference law.
One precise construction uses the FSR height-modified rows on increasing
sublevels of `U(t,x0+(t-s)v0,v)`. They have the full bounded-action
likelihood and reverse likelihood. Their stopped laws agree before the
first exit from any common smaller sublevel, by stopped uniqueness.
Pasting these consistent stopped kernels gives the locally defined
q_ref family. It cannot explode: the upper-row maximal bound is uniform
over the modifications, and at this fixed classical stage a bounded
velocity path stays in a compact set on which U along the deterministic
reference path is bounded. Thus the increasing height exits leave every
finite time interval with probability tending to one.

The same stopped uniqueness identifies any other q_ref law. The
consistent Markov kernels, or the same unique-law pasting at stopping
times, give the conservative time-inhomogeneous strong Markov reference
required by NDF. Its deterministic ballistic spatial path stays fixed
under later velocity restarts. This uses local bounded action at a fixed
classical stage; it is not an assertion of uniqueness for an arbitrary
weak limiting rough row.

Likewise, stopped uniqueness identifies the original UGL law with any
constructed law using q_U before a compact/height stop in the source
region. The original UGL existence, class-D source and honest exits are
retained. No separate global source bound outside that region is needed.

## 4. Actual displacement estimates and source-weighted action

Let `0<h<=1`, put `D_u=X_(s+u)-X_s-u V_s`, and use the original
actual full law, including its stated midpoint continuation after tau.
Conditionally at time s, the upper stable row and increment evenness give

    P(sup_(r<=u)|D_r|>d | F_s)
                         <=min(1,C u^(1+sigma)d^(-sigma)). (OSF10)

This follows from `sup|D_r|<=u sup|V_(s+r)-V_s|`; it does not require
a full first velocity moment. Consequently, for p_theta from (OSF2),

    E |D_u|^p_theta <=C u^(p_theta k_kin),
    E min(1,|D_u|^sigma)
             <=C u^(1+sigma)log(e/u).                 (OSF11)

The logarithm is the honest critical sigma-moment of the displacement
truncated at one. It follows by integrating (OSF10) from its natural
threshold `u^k_kin` to one. It cannot be replaced by an untruncated
sigma-moment, which generally diverges.

At any time before the original domain exit and while |D_u|<=1,
Hölder's inequality, (OSF3), and (OSF11) give

    E[1_live U_(s+u)^gamma |D_u|^theta]
       <=(E[1_live U_(s+u)])^gamma
                         (E |D_u|^p_theta)^(1-gamma)
       <=C B_(s+u)^gamma u^(theta k_kin).              (OSF12)

Correlations between the height and displacement are allowed here.
The source is evaluated under the SAME actual law. Its nonnegative
stopped value bounds the live-height expectation in (OSF12).

## 5. Temporary stopping proves the full comparison

For a mixed initial history at time s, retain that history and current
phase as an initial parameter. On a live branch, stop at the first of:
the original-domain exit, `|D_u|>=1`, `U>=N`, and the block endpoint.
An entrance already at height >=N is included. After this stop, paste
the exact q_ref continuation from the literal current phase. On branches
already past the original-domain exit, start q_ref immediately.
Call the resulting full law P_N. Its reference Q uses q_ref throughout,
with the identical initial history distribution.

These are actual laws. Before the temporary stop, the difference of
their rows has a deterministic finite full square-action bound: U<=N,
|D|<=1, and the reference-point height is at most
`(sqrt(N)+C_Q)^2`. The FSR marked likelihood between them is therefore
positive and mean one. Stopped uniqueness identifies P_N's pre-stop
piece with the actual original UGL piece. All rates remain even, so
the symmetric-truncation drift and the exact transport are unchanged.

The full rate entropy formula and (OSF4), (OSF11)-(OSF12) yield, uniformly
in N,

    KL(P_N||Q)
       <=C_Q int_0^h B_(s+u)^gamma u^(theta k_kin)du
                   +C_Q h^(2+sigma)log(e/h).           (OSF13)

One may first perform the likelihood calculation on finite symmetric
annuli, then use the same bounded-action passage as FSR. No mark tail
or compensating drift is omitted.

Couple P_N and the actual law identically before the temporary stop.
Optional sampling of the original class-D source gives a height-hit
probability at most B_(s+h)/N, including its actual overshoot. The
deviation hit has probability at most C h^(1+sigma) by (OSF10).
Let `e_dom(s+h)=P(tau<=s+h)`. Pinsker, projection to position, and this
coupling therefore give, with nu_(s,h) the spatial reference mixture,

    ||mu_(s+h)-nu_(s,h)||_TV
       <=C[e_dom(s+h)+h^(1+sigma)+B_(s+h)/N]
         +C_Q{int_0^h B_(s+u)^gamma u^(theta k_kin)du
                              +h^(2+sigma)log(e/h)}^(1/2).

Let N tend to infinity. The RESULT is

    ||mu_(s+h)-nu_(s,h)||_TV
       <=C[e_dom(s+h)+h^(1+sigma)]
         +C_Q{int_0^h B_(s+u)^gamma u^(theta k_kin)du
                              +h^(2+sigma)log(e/h)}^(1/2). (OSF14)

The probability distribution mu here is the original actual selector
law. It has never been globally replaced by a height-modified row.
The temporary height stop leaves no B/H error in (OSF14). Its purpose
was to justify the likelihood under a deterministic action bound, after
which its source-paid probability tends to zero.

## 6. Zero birth and the exact communication exponent comparison

On a general last block ending at t, (OSF14) gives

    error <=C e_dom(t)+C h^(1+sigma)
       +C_Q B_t^(gamma/2) h^[(1+theta k_kin)/2]
       +C_Q h^(1+sigma/2)sqrt(log(e/h)).               (OSF15)

On a block starting at the zero-birth time, use B_u=b0+a u and the
concavity inequality `(b0+a u)^gamma<=b0^gamma+a^gamma u^gamma`.
After the ZBU classical limit b0->0, the estimate becomes

    error <=C e_dom(h)+C h^(1+sigma)
       +C_Q a^(gamma/2) h^rho_0
       +C_Q h^(1+sigma/2)sqrt(log(e/h)),
    rho_0=[1+gamma+theta k_kin]/2.                    (OSF16)

Choosing theta sufficiently close to theta_* makes rho_0>1, so the
certified birth-block error is o(h), at every fixed metric. Its exact
supremal exponent at fixed kappa is

    sup_(theta<theta_*) rho_0=1+theta_*/2
        =1+sigma(2beta-sigma)/[2(2beta+sigma)]
        <1+sigma/2<1+sigma.                          (OSF17)

To verify the equality, substitute theta_* into gamma: then
`gamma_*=2sigma/(2beta+sigma)` and
`gamma_*+theta_* k_kin=1+theta_*`. Since kappa>sigma, even optimizing
kappa within the allowed interval gives only the supremum

    1+sigma(2-3sigma)/[2(2-sigma)].                    (OSF18)

Thus this additive whole-law estimate still does NOT become smaller
than the rare unit-spatial-gap mass scale `h^(1+sigma)` as h decreases.
Dividing its dominant certified bound by that scale diverges. This is
a limitation of the bound, not a lower bound on the actual error or
an impossibility theorem for a source-sensitive rare-channel argument.
The metric constants and a's regularizer source are also retained;
they cannot be kept uniform while sharpening the metric without proof.

Each reference mixture in (OSF14) has the NDF spatial smoothing and
translation bounds. Combining them as in SFL32 yields another positive
spatial L1 Besov estimate after actual domain exhaustion. Depending on
the chosen order and exponents it need not improve SFL's optimized
Besov exponent. The material improvement here is the same-law,
source-weighted, zero-birth comparison without a final height cutoff.

## 7. Remaining interface

The next missing estimate is a relative comparison on an actual rare
communication component, including its original source and literal
receipt height, or a signed source-selector estimate that avoids the
whole-law additive loss. Bare convergence of (OSF16), phase density,
or a positive reference common component without its quantitative mass
does not supply that interface. The unrestricted target stays open.
