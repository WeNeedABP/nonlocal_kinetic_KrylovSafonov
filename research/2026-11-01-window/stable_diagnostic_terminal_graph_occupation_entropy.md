# The terminal graph example has absolutely continuous occupation and finite averaged entropy

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: direct auxiliary consequence of the audited JFG construction
and CTG initial-kernel comparison. This concerns the ONE constructed
law, not arbitrary stable-comparable kinetic laws.

## TGE1. A finite-stage entropy budget independent of the frequencies

Keep JFG's focal coordinates `(Y_t,V_t)`, with `Y=X+(T-t)V`, and its
joint torus Haar probability pi. Start with focal Haar distribution,
as in JFG. Write `tau_n=T-h_n`, `h_(n+1)<h_n/2`, and
`d_n=tau_(n+1)-tau_n=h_n-h_(n+1)`. The coefficient is additive until
`tau_1>T/2`. At stage n the exact actual density is

    rho_t=P_(tau_n,t) f_(n-1)+epsilon H_n(t) f_(n-1) phi_n,
    0<=H_n<=1,  |phi_n|<=1.

The additive operator P is an L-infinity contraction. Inductively,

    ||f_(n-1)||_infinity<=(1+epsilon)^(n-1),
    ||rho_t||_infinity<=(1+epsilon)^n
                          for tau_n<=t<=tau_(n+1).       (TGE1)

JFG's positivity and exact finite-stage marginal identification are
being used; no inequality for an arbitrary prescribed surrogate
density is substituted. Relative entropy against pi therefore obeys

    0<=Ent_pi(rho_t)<=n log(1+epsilon).                  (TGE2)

The elapsed stage lengths have the exact summation identity

    sum_(n>=1) n d_n=sum_(n>=1) h_n<=2 h_1.

It follows by finite summation by parts and `N h_(N+1)->0`.
Consequently

    integral_(tau_1)^T Ent_pi(rho_t) dt
                      <=2 h_1 log(1+epsilon).           (TGE3)

This bound is independent of every high spatial frequency k_n and
of the pointwise terminal entropy divergence. The coefficient may
write arbitrarily fine spatial digits near T, but this particular
geometric schedule has a finite time-integrated marginal entropy
budget.

## TGE2. Every initial point before the additive wait has the same property

For an arbitrary initial focal point z (or initial distribution),
CTG proves at tau_1 that its law is at most `C_(T,sigma) pi`.
Applying the same positive actual transition through any finite
stage gives

    Law_z((Y_t,V_t) mod 2pi)<=C rho_t pi,  tau_1<=t<T.

Thus this law has a density q_t satisfying

    Ent_pi(q_t)<=log C+n log(1+epsilon)
                                     on stage n,
    integral_(tau_1)^T Ent_pi(q_t)dt
                     <=h_1 log C+2h_1 log(1+epsilon).   (TGE4)

Before tau_1 the additive kinetic kernel is smooth for every positive
elapsed time. On any positive-time strip its density and entropy are
bounded. This uses only the initial additive wait and is uniform in
the later stage frequencies. The reference law at T itself is still
singular and supported on the terminal velocity graph.

## TGE3. Additive continuation after the focal terminal time

Extend the same actual law after T by coefficient one. For elapsed
time u>0, the focal additive convolution kernel on the joint torus has
Fourier multiplier

    exp[-integral_0^u |l-r k|^sigma dr],   (k,l) in Z^2.

For `0<u<=1`, homogeneity and compactness for affine functions on
[0,1] give

    integral_0^u |l-r k|^sigma dr
                >=c_sigma [u |l|^sigma+u^(1+sigma)|k|^sigma].

Indeed put r=u z and compare the norm of `l-u z k` on [0,1] with
`|l|+|u k|` on its two-dimensional unit sphere. The Fourier sum then
gives the explicit kernel bound

    ||p_u||_infinity<=C_sigma u^(-1-2/sigma).         (TGE5)

Convolution with ANY terminal probability, including the singular
graph measure at T, has a smooth density bounded by the same quantity.
Its entropy is at most

    C_sigma+(1+2/sigma) log(1/u),

which is integrable over every interval `0<u<=u_0<=1`.

## TGE4. What this says about occupation and information

At every deterministic positive time other than T, the constructed
law has an absolutely continuous joint focal torus distribution.
It follows that its real joint focal distribution is absolutely
continuous as well: the projection modulo 2pi of any real planar
Lebesgue-null set is null, by decomposing into countably many lattice
cells. The time-dependent physical change `(y,v)->(y-(T-t)v,v)` has
determinant one. Fubini therefore gives

    dt Law(X_t,V_t) << dt dx dv

on every positive-time strip of this constructed real law. The single
exceptional terminal time has zero dt measure. In particular no
positive-occupation velocity graph or receiving hyperplane carrier
exists for this specific law.

The entropy bounds TGE3--5 concern the wrapped focal marginal against
Haar, not an unproved entropy bound for unwrapped tails or for retained
source labels. They do NOT bound conditional raw information in TGI.
Indeed ISP gives raw/noisy separation for this same law under one
fixed unbounded source-time density, despite its ordinary occupation
being absolutely continuous and its unweighted wrapped marginal
entropy being integrable. The bounded occupation-source information
gate remains a separate obligation.
