# HCC36 — Exact hard-cap copy clock and its native noise ceiling

21 November 2026 UTC. Author: `/root/direct_proof`, following a
joint discussion with `/root` about the full original receiving
conjugate and a correction from `/root/contact_current` and
`/root/height_particles` concerning the fine noise term.

**Auxiliary theorem and closure calibration; independent audit requested.**
The complete copy term has a risk times logarithmic-risk bound. The
large-parameter double-exponential height weight does not, by itself,
beat this bound: the actual hard-cap noise limits the fine exponent.
No target theorem or counterexample is claimed.

## 1. Exact positive causal kernel

Fix structural `a,c>0` with `t_*=a c^(-sigma)>=T_0` in the
NQF32/HLS32 regime. Use their positive hard-cap law with Levy measure

    M_h = a integral_0^h integral_(|w|<=c s^(1/sigma))
                    delta_((s-h)w,w) |w|^(-d-sigma)dw ds,

and density

    K_h(x,v) = |det S_h|^(-1) p_(t_*)(S_h^(-1)(x,v)),
    S_h = c diag(h^(1+1/sigma) Id_x,h^(1/sigma) Id_v).
                                                               (C1)

The current vertical copy row is exactly

    b_h(w)=a 1_(|w|<=c h^(1/sigma)),
    B_h f = (1/2) integral b_h(w) delta_(0,w)^2 f nu(dw).
                                                               (C2)

All original physical rows, true height receivers, and native fields
are absent from the following kernel identity; they enter only in
the separate actual-law balance where this copy is subtracted.

Direct differentiation of the characteristic exponent gives

    partial_h K_h = B_h K_h + v.grad_x K_h.                    (C3)

For example the moving slope `(s-h)` contributes
`-xi.partial_eta` to the characteristic exponent, which is the
Fourier transform of `v.grad_x K_h` in the convention
`hat f(k)=integral exp(i k.z)f(z)dz`. The radial cap does not need
to be differentiated for this endpoint formula: the integrand is
written in the original variable s and only its upper limit and
the slope move. This also follows from NQF's commutator identity.

Put `Q=d+2d/sigma`, `alpha=1+1/sigma`, `beta=1/sigma`, and
`Z=(X,V)=S_h^(-1)(x,v)`. The scaling derivative in C1 and C3 give
the exact pointwise relation

    h (B_h K_h)/K_h
      = -Q -(alpha X+V).grad_X log p_(t_*)(Z)
             -beta V.grad_V log p_(t_*)(Z).                  (C4)

HLS32's fixed-intensity logarithmic score estimate therefore proves

    |B_h K_h(z)|/K_h(z)
       <=(C/h) Theta(S_h^(-1)z),
    Theta(Z)=1+|Z| log(2+|Z|).                               (C5)

The constant depends on the fixed observer and structural tuple,
but not on the age, prior, height, or height-weight parameter.
This is a bound for the COMPLETE vertical copy generator, not for
each individual mark or either separate sign of an infinite current.

## 2. The required exponential moment is an own-noise statement

For some structural eta>0 and C<infinity,

    integral exp[eta Theta(Z)] p_(t_*)(Z)dZ <= C.              (C6)

Here is a direct proof. The normalized Levy measure has bounded
jumps, say `|e|<=M`, and finite second moment. Its directional
cumulant satisfies, for r>=0 and every unit vector u,

    log E exp(r u.Z) <= C_* r^2 exp(Mr).

This follows from `cosh y-1 <= (y^2/2) exp(|y|)` and the Levy
cumulant; infinite small-jump activity causes no problem. Choose
`r=(2M)^(-1)log R` in Chernoff's inequality. For sufficiently
large R the cumulant term is smaller than a fixed fraction of
`rR`, so

    P(u.Z >= R) <= C exp[-c R log(2+R)].

A finite coordinate union gives the same bound for `|Z|`, with
different structural constants. Integrating this tail proves C6
for sufficiently small eta. No density estimate or original-law
tail bound is being assumed.

## 3. The complete Brier copy term

Freeze any finite two-color augmented source measure
`Xi_i(dz,dH)`, with total unweighted mass m, and any measurable
height weight `0<=g(H)<=1`. Set

    p_i(y)=integral g(H)K_h(y-z)Xi_i(dz,dH),
    p=p_0+p_1,    b_i=p_i/p,
    beta_i=b_(1-i)^2,
    D=integral p_0 p_1/p dy.
                                                               (C7)

For nonzero colors the densities are strictly positive. Euler's
identity says `sum_i integral p_i beta_i =D`. The complete copy
term is

    C_b = sum_i integral beta_i B_h p_i dy >=0.                (C8)

Its nonnegativity is the usual concavity/self-adjoint jump identity
for the Brier perspective. On a positive age floor it is finite:
the first variations are bounded by one and the kernel's full
generator has finite L1 norm. C5 also supplies this finiteness
directly by C6.

The bound is

    0<=C_b <=(C/h) D [1+log(m/D)].                            (C9)

The zero-risk case has its continuous interpretation. To prove it,
take the reference base measure consisting of the actual source
`Xi_i` and an independent normalized noise `Z~p_(t_*)`; its mass
is m. On this base the nonnegative decision weight is

    w_i = g(H) beta_i(z+S_h Z),      0<=w_i<=1,
    sum_i integral w_i =D.

The probability with density `w_i/D` relative to this base has
relative entropy at most `log(m/D)` with respect to its normalized
base, since `log w_i<=0`. The elementary exponential-moment
entropy inequality and C6 give

    sum_i integral w_i Theta(Z)
           <= C D [1+log(m/D)].                              (C10)

Combining C5 and C10 proves C9. This proof permits singular phase
priors, arbitrary correlations of the actual height with the source,
and arbitrary nonnegative weights bounded by one. It transfers no
source budget between probability laws. The exponential moment is
used only under the independent observer's own noise.

The exact causal current subtracts C8. Thus C9 gives a negative
copy cost `-C D[1+log(m/D)]/h` in that balance. It does not estimate
the original physical contribution or the copied height cross.

## 4. What the resulting scalar comparison would actually say

This section is a conditional calculation, not an assertion of a
complete native balance. Suppose all its actual terms were proved to
give, along one true decreasing-age horizon `h=T-t`,

    dD >= -[(C_0/h)D L+(C_1/h)D L^theta+C_epsilon D L]dt,
    L=1+log(m/D),       0<=theta<1,                            (C11)

with only additional favorable measures. All source and exit faces
would have to be included before C11 could be used. The coefficient
`C_epsilon` may depend on a fixed height-weight parameter; `C_0`
is the leading copy-clock coefficient.

On every positive age floor this gives

    dL <= [(C_0/h)L+(C_1/h)L^theta+C_epsilon L]dt.

For `C_0>0`, set `U=L^(1-theta)` and use an integrating factor.
The inhomogeneous term is proportional to `1/h`; against the
factor `h^((1-theta)C_0)` it is integrable at zero. Consequently

    L(t,T-t) <= C_epsilon' (T-t)^(-C_0).                     (C12)

The constant retains the positive coarse value, the finite horizon,
and the source coefficient. A physical-time source proportional to
`epsilon A D L` changes this constant; it does not change the
leading age exponent `C_0`. Favorable singular measures cannot
spoil this upper comparison for L. This is first a positive-floor
statement, with the actual endpoint values retained.

For any fixed epsilon, finite actual heights and two nonzero color
masses do make the coarse weighted risk strictly positive: a
strictly positive weight at every finite height leaves each color
with positive mass, and the common positive kernel makes both
observed densities positive. No uniform lower bound as epsilon
grows follows or is needed for this elementary positivity statement.

## 5. The true double-exponential fine face includes the copy tail

Consider the height weight

    g_epsilon(H)=exp[-2(exp(epsilon H)-1)].                   (C13)

Assume a genuine same-time native gap on the ENTIRE classified
carrier: opposite source heights at most M have kinetic separation
at least `c exp(-C_gap M)`, in the metric

    d_sigma((x,v),(x',v'))
       =max(|v-v'|,|x-x'|^(1/(1+sigma))).

No such gap is proved by this note. If it is only local, all
outside-carrier errors must remain.

Set `M=kappa log(1/h)`, with `C_gap kappa<1/sigma`.
A nearest-low-height-set classifier gives

    D(h) <= m exp[-2(h^(-epsilon kappa)-1)]
       + C m exp[-c h^(-gamma)log(1/h)],
    gamma=1/sigma-C_gap kappa>0.                             (C14)

Indeed the first term is the literal weighted high-height mass.
For the second, velocity noise at the gap scale has normalized
threshold comparable to `h^(-gamma)`; the spatial threshold is
its `(1+sigma)`th power, up to fixed constants. C6's tail bound
pays both. It is not legitimate to omit the second term because
the height weight is very small.

Thus the fine lower growth supplied by C14 is at most the power

    min(epsilon kappa, 1/sigma-C_gap kappa).                 (C15)

Optimizing kappa gives the available exponent
`epsilon/[sigma(epsilon+C_gap)]`, strictly below `1/sigma`
for every finite epsilon. A genuinely spatial gap, with classification
using the spatial observation alone, replaces `1/sigma` in this
calculation by `1+1/sigma`; it does not give an unbounded exponent.

Therefore C12 contradicts this fine estimate only after a STRICT
comparison between its leading copy coefficient and the actual
available noise-limited fine exponent. Increasing epsilon alone
does not settle that comparison.

## 6. Passive spatial calibration of every universal copy coefficient

There is a particularly sharp check on any proposed universal C9.
Take two fixed point priors of equal positive mass at
`(x_0,0)` and `(x_1,0)`, with `x_0!=x_1`, and constant weight one.
This is a passive observation experiment, not an admissible full-row
physical law for the target. The kernel is exactly the same K_h.

Because both source velocities are zero, C3 gives

    partial_h p_i=B_h p_i+v.grad_x p_i.

The transport term integrates to zero in the Brier perspective;
all tails are controlled by the bounded-jump moments. Hence

    D'(h)=C_b(h).                                           (C16)

Classifying by the nearer spatial point gives

    D(h)<=C exp[-c h^(-alpha)log(1/h)],
    alpha=1+1/sigma.                                       (C17)

Only a spatial noise fluctuation of fixed nonzero size can cause
an error; its normalized threshold is comparable to `h^(-alpha)`.
This is a direct application of the proved bounded-jump tail, with
no unproved density asymptotic.

If C9 held for these priors with one constant `C_0<=alpha` at all
sufficiently small ages, C16 would imply

    L(h)<=L(H)(H/h)^(C_0),

whereas C17 implies `L(h)>=c h^(-alpha)log(1/h)`.
This is impossible. Thus a literal universal constant in the
linear-logarithmic copy clock must exceed `1+1/sigma`; at the level
of leading exponents its lower threshold is at least that value.

This calibration does not bound the complete ORIGINAL physical
current from above or refute a same-prior improvement after its
positive contribution is retained. It shows exactly why dropping
that contribution and trying to beat the universal copy bound with
the weight C13 cannot complete the native argument. A strict actual-law
discount, a retained positive physical term, or a different complete
comparison is still required.

## Exact inputs

- NQF32, `research/2026-11-19-morning-continuation/notes/alternative_nonstable_causal_exact_convolution_factor.md`,
  `25eef00f7e38a093d58ed686a7d24bec6afdd986`, and matching reviews
  `6b48c9cec1c7ad7e96d0db59697733f9356059bc`,
  `1fc7d13b593a42fbb70728f798305c1857c2ea85`, all read completely.
- HLS32, `alternative_hardcap_logarithmic_relative_derivatives.md`,
  `45888cc3a772c172f21c440acb256128158c01d1`, and matching review
  `52d51177428f17a43746b9a846de363e280cc32c`, read completely.
- HCE32, `receiving_hardcap_complete_entropy_current_and_faces.md`,
  `d81fc9f8e3fec2a53b71ff7ac65a43e5fb45d28b`, read completely for
  the exact complete-copy/current and endpoint conventions.
- HHD36, `particle_hardcap_hessian_decay_and_holder_score.md`,
  `6c2c71442085f65e08840812a61c60ee935cc464`, independently audited
  at `../audits/direct_audit_hardcap_hessian_decay.md`,
  `3f0015fa819dc5cfb58f058dd3e896d74970be8d`.

