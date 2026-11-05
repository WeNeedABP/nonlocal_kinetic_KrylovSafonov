# Spatial total-variation derivatives for every stable order

Version ASD1, 2026-10-24. Written candidate, author checked; separate
review pending. This removes the restriction sigma>1 from the actual-law
spatial derivative estimate, while retaining position independence.
It does not remove that structural hypothesis from the target problem.

The Fourier input is the audited CFO1.4 in
`closed_focus_occupation.md`, frozen blob
`89101a60b6afba1373f5c74e6b8c69d73a740373`, whose full review is
`closed_focus_audit.md`, blob
`e1f3881c125b49de9600f0c2d4c68ed6b2ffe37e`. Its hypotheses and conclusion
hold for every 0<sigma<2. The measure-valued Fourier inversion method is
the one reconstructed in FLS2--FLS3; the moment and scaling steps that
formerly required sigma>1 are replaced below.

## ASD1 — Statement and the permitted baseline class

Fix d=1, 0<sigma<2, and 0<lambda<=Lambda. Consider an actual closed
velocity process with coefficient

    k(t,v,w)=b_0(t,w)+r(t,v,w),
    lambda<=b_0<=k<=Lambda,
    r>=0,  r(t,v,w)=0 for |w|<delta,

for some delta>0. All coefficients are Borel and even in w, and b_0 is
independent of v. This includes the constant-below-delta class. Let
g_min<=g(t)<=g_max be a deterministic positive Borel weight. From an
arbitrary initial probability law, define

    X_t=X_s+integral_s^t g(r)V_r dr.

For every integer j>=0 the actual joint law mu_t of (X_t,V_t) has a
finite-measure j-th distributional spatial derivative, and

    ||partial_x^j mu_t||_TV
       <=C_j (t-s)^(-j(1+1/sigma)).                    (ASD1.1)

The constant depends only on j,sigma,lambda,Lambda,g_min,g_max. It is
independent of delta, the coefficient oscillation, the starting time,
the initial state or law, and the interval duration. For j=0, the
left side is one. No finite moment of the initial velocity or of the
large jumps is required.

The proof first establishes a deliberately nonoptimal polynomial
small-gap estimate for a process with jumps bounded by one. It restores
all large jumps at unit physical time, and only then rescales the full
kernel. Rescaling the small-jump estimate itself would not justify
the intrinsic exponent in ASD1.1.

## ASD2 — Fourier decay after deleting the large jumps

Let A_< be the velocity generator with coefficient k(t,v,w) restricted
to |w|<=1. Its actual process has the same bounded-increment additive
baseline and a finite accepted residual. Add an independent constant
lambda tail on |w|>1. The resulting coefficient k_+ equals k on the
unit ball and lambda outside. It lies in the CFO1 class, with
deterministic baseline b_0 on the unit ball and lambda outside, and
residual cutoff min(delta,1). Thus its weighted Fourier operator obeys

    ||P_(s,t)^(xi,+)||<=C exp(-c(t-s)|xi|^kappa),
    kappa=sigma/(1+sigma).                            (ASD2.1)

Let q=lambda integral_(|w|>1)|w|^(-1-sigma)dw, and let J be the Markov
operator of one normalized tail jump. Both are independent of time and
the current state. Conditioning on the independent tail Poisson process
gives a bounded-operator expansion. One explicit inversion avoids any
strong-continuity assumption on bounded Borel functions. Put

    R_(s,t)^xi=exp(q(t-s))P_(s,t)^(xi,+).

The first/last tail-jump expansions express R as the time-ordered series
formed from the small-jump evolution P^< and the bounded operator qJ.
Inverting that Volterra series gives

    P^<=R-R*(qJ)*R+R*(qJ)*R*(qJ)*R-... ,               (ASD2.2)

where * denotes integration over ordered intermediate physical times.
This identity can be checked by substituting the tail-Poisson expansion:
terms with any positive number of specified tail jumps cancel. All
series and their products are absolutely convergent in operator norm
on a bounded time interval, by the factorial bound for ordered time
integrals and ||J||=1. Equivalently this is the bounded-perturbation
Duhamel formula, proved here from the actual independent-tail process.

Applying ASD2.1 to every R factor in ASD2.2 yields

    ||P_(s,t)^(xi,<)||
       <=C exp[-c(t-s)|xi|^kappa+(1+C)q(t-s)].         (ASD2.3)

In particular, on durations at most one the harmless positive exponent
can be absorbed in the prefactor. This estimate is uniform in all
small-jump coefficients and their cutoff. The weighted phase is
unchanged by an instantaneous tail jump, so the same argument applies
to every g in the stated bounds.

## ASD3 — A polynomial short-gap spatial derivative estimate

For the small-jump process on a duration Delta<=1, velocity increments
form a square-integrable martingale. Evenness removes every truncated
drift, and

    E sup_(s<=r<=s+Delta)|V_r-V_s|^2<=C Delta.           (ASD3.1)

This follows from the L2 maximal inequality and
integral_(|w|<=1)w^2 k(t,v,w)|w|^(-1-sigma)dw<=C Lambda.
It holds for every 0<sigma<2, conditionally on every initial state.

Partition the duration into three equal blocks. Center the weighted
phase about its initial velocity exactly as in CFS2: if the full
endpoint is t and G(b,e)=integral_b^e g(r)dr, use block phases

    Y_j=integral_(b_j)^(e_j)g(r)(V_r-V_(b_j))dr
                        +G(e_j,t)(V_(e_j)-V_(b_j)).

Their sum is the centered whole phase. The block operator equals

    exp(-i xi G(b_j,t)v)
       P_(b_j,e_j)^(xi,g,<)
          (exp(i xi G(e_j,t)(dot))f)(v).

Thus ASD2.3 supplies its Fourier decay. Also ASD3.1 implies

    E|Y_j|^2<=C Delta^3,
    E|Y_j|<=C Delta^(3/2).                             (ASD3.2)

The block operator is operator-norm C1 in xi, with bounded derivative
and a Lipschitz first derivative. The derivative difference is bounded
by |u|E|Y_j|^2, and the ordinary difference by |u|E|Y_j|. In each
differentiated and differenced product of the three block operators,
at most two factors are used. At least one remaining block supplies
the factor exp(-c Delta |xi|^kappa). Consequently the centered terminal
velocity measure M_Delta^xi satisfies, after harmless constants,

    ||M_Delta^xi||+||(M_Delta^xi)'||
       <=C exp(-c Delta |xi|^kappa),
    ||(M_Delta^(xi+u))'-(M_Delta^xi)'||
       <=C |u| exp(-c Delta |xi|^kappa),  |u|<=1.        (ASD3.3)

Here the omitted factors Delta^(3/2) and Delta^3 were bounded by one;
no false scale-invariant moment assertion is being used. The bounds
are deliberately allowed to lose polynomial powers of Delta below.

For F_j(xi)=(-i xi)^j M_Delta^xi, direct frequency integration gives

    integral ||F_j||+integral ||F_j'||<=C_j Delta^(-K_j),
    integral ||F_j'(xi+u)-F_j'(xi)||dxi
       <=C_j |u| Delta^(-K_j),
    K_j=(j+1)/kappa.                                  (ASD3.4)

Indeed polynomial weights of degree at most j are integrated against
exp(-c Delta |xi|^kappa); the lowest frequency part is harmless since
Delta<=1. The same estimate applies after a frequency shift by |u|<=1.

TV-continuity gives strong measurability. Bochner Fourier inversion,
integration by parts, and the frequency shift u=pi/x show that the
inverse transform H_j obeys

    ||H_j(x)||_TV<=C_j Delta^(-K_j) min(1,|x|^(-2)),

with a change of the constant on a fixed bounded x interval. Scalar
testing identifies it with the actual spatial derivative, as in FLS3.
Therefore, for every initial probability law,

    ||partial_x^j mu_Delta^<||_TV<=C_j Delta^(-K_j),
    0<Delta<=1.                                       (ASD3.5)

Spatial translations by the centered initial-velocity phase have no
effect on the TV norm. This is the only small-gap estimate used next.

## ASD4 — Restoring all large proposals at unit time

Represent every jump of the original full process with |w|>1 by a
single independent upper proposal process of intensity
Lambda 1_(|w|>1)|w|^(-1-sigma)dw dt, with an independent uniform
acceptance mark. Its rate q_Lambda is finite for every sigma>0. All
remaining drivers have |w|<=1 and are independent of that proposal
configuration.

Condition on the entire large-proposal configuration on a unit time
interval: its N times, increments and acceptance uniforms. N is Poisson
with parameter q_Lambda. Between successive proposal times the actual
process has the small-jump transition from ASD3. At a fixed proposal
time, the prescribed acceptance uniform defines a Borel velocity map

    v -> v+w if the uniform is at most k(t,v,w)/Lambda,
    v -> v otherwise.

The induced operator J_i preserves probability and contracts total
variation. Crucially it is independent of x and leaves x unchanged;
it therefore commutes with distributional spatial derivatives. The
small-jump transition operators also commute with spatial translations,
hence with those derivatives, and contract TV on signed measures.
These assertions do not require a velocity density or continuity of
the acceptance map.

Of the N+1 time gaps, at least one has length Delta>=1/(N+1). Apply all
j spatial derivatives to the transition across a longest gap, using
ASD3.5 on the probability law entering it. Commute those derivatives
through every subsequent acceptance map and small-jump transition.
Their TV contractions give the conditional bound

    ||partial_x^j mu_1 | configuration||_TV
       <=C_j (N+1)^(K_j).                             (ASD4.1)

This notation denotes the derivative of the conditional endpoint law,
not conditioning a previously differentiated random variable. Averaging
over the independent configuration and using the finite polynomial
moments of a Poisson variable yields

    ||partial_x^j mu_1||_TV<=C_j.                      (ASD4.2)

The magnitudes of the conditioned large jumps do not enter this bound.
In particular no nonexistent first large-jump moment is used when
sigma<=1. The conditioned pieces are all parts of one actual process;
conditioning future proposals does not condition any future small-noise
increments. The same argument permits a deterministic bounded positive
weight g throughout the interval.

## ASD5 — Intrinsic scaling only after the full process is recovered

For a full-process duration t-s=ell>0, translate the initial velocity
and use

    V-v_0=ell^(1/sigma) V_tilde,
    X-X_s-v_0 integral_s^t g(r)dr
                     =ell^(1+1/sigma) X_tilde.

The rescaled coefficient is the original full k evaluated at the
rescaled time, base velocity and increment. It has the same lower and
upper bounds, its deterministic baseline remains independent of
velocity, and its residual cutoff is delta/ell^(1/sigma). The weight
becomes g(s+ell r), retaining the same bounds. Thus the unit-time full
estimate ASD4.2 applies uniformly. Spatial differentiation contributes
exactly ell^(-j(1+1/sigma)), proving ASD1.1. Mixture over arbitrary
initial states preserves the estimate.

This last step is legitimate for the full class because kinetic
rescaling preserves its global stable bounds. No analogous claim was
made for the jump-truncated process: its truncation radius would change,
and its high moments would not remain scale uniform.

## ASD6 — Scope of possible downstream uses

The result supplies the spatial derivative input for the earlier Fisher
interpolation without a sigma>1 restriction. It does not by itself make
every physical/auxiliary-time integral finite: those exponents must
still be checked. In particular a later estimate involving
integral_0^1 h^(-3/(2sigma+2))dh requires sigma>1/2. No all-order flux or
Holder conclusion is inferred here solely from ASD1.1.

Position independence, or an explicitly verified closed-coordinate
reduction to it, remains necessary for the Fourier input and for the
large-proposal maps to commute with the spatial derivative. The target
permits arbitrary independent x and v dependence, which this theorem
does not cover.
