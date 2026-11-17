# Actual reset descendants are dominated at fixed age, with an inverse-age loss

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Abbreviation: RCD27. Status: complete auxiliary identity, independent audit
requested. This sharpens the fixed-age domination bookkeeping in inherited
RMG; it does not supply a zero-age source trace or a representation of the
CWG limiting forward equation.

## 1. Exact actual-process hypotheses and source

Let an existing conservative, time-inhomogeneous Markov kinetic law on
`(X,V,I)` run on `[0,H]`, with immutable original color `I`. Its generator
contains the genuinely marked constant-rate channel

    a [R-Id],   R f(x,v,i)=integral eta(dw) f(x,w,i),   a>0.

All residual jumps, compensation, and the original full drift are retained.
Let `P_(s,t)` be this SAME full continuation, `mu_t` its finite law of
constant total mass `M`, and

    B_s(dx,dw,di)=mu_s^(X,I)(dx,di) eta(dw).              (RCD1)

Let `N_t` count the genuine channel marks. The channel is driven by its
actual rate-a Poisson clock, so its count increment on any deterministic
length-h interval is Poisson with mean `a h`. Normalized expectations below
are multiplied by `M` when the original law is a finite measure.

The Markov hypothesis can be replaced by retaining the complete actual
history in the state and using the actual post-reset Palm continuation.
It cannot be removed while still declaring an arbitrary phase-only kernel.
In particular, CWG's abstract forward limit is not by itself an actual
process with this counting channel.

## 2. Counted descendant identity

For every nonnegative Borel endpoint test `F(t,x,v,i)`, the compensation
formula followed by the actual future Markov property gives, for fixed t,

    integral_0^t B_s P_(s,t) F_t ds
        = (M/a) E[N_t F(t,X_t,V_t,I)].                  (RCD2)

Indeed, first write the right side as the sum of the conditional future
expectations after each genuine reset. At a reset at s, its receiver is
eta and its incoming `(X,I)` is unchanged. Its predictable compensator is
exactly `a ds eta(dw)`. No reset is removed after s: a future path with
several resets is counted once for EACH of its qualifying birth marks.
This is an all-descendant identity, distinct from RMG's last-reset formula.
Tonelli is valid for all nonnegative tests, without boundedness assumptions.

Define the spacetime occupation and the all-descendant measure by

    m(dt,dz)=dt mu_t(dz),
    D(dt,dz)=dt integral_0^t (B_s P_(s,t))(dz) ds.

Disintegration of (RCD2) gives

    D=k m,    k(t,z)=(1/a) E[N_t | t,Z_t=z].           (RCD3)

The conditional expectation uses the normalized law. Formula (RCD3) also
holds after ANY Borel observation of `(t,Z_t)`, including `(t,PX_t,I)`, by
conditioning the same count on that observation. Thus every fixed Borel
zero-occupation event transfers to the complete reset-descendant family.
The physical time and original color are retained; no later reset time is
revealed to the observer.

For `1<=p<infinity`, conditional Jensen and the Poisson count give

    integral k^p dm
       <= (M/a^p) integral_0^H E[N_t^p] dt
       <= C_p M H a^(-p) [(aH)+(aH)^p].              (RCD4)

The elementary Poisson bound used here follows, for example, by splitting
its mean below or above one and applying the exponential moment to the
centered count in the latter case. Constants depend on p, and on no
residual coefficient, observation width, or spatial density. For fixed
H and a this is a true uniform Lp domination bound.

## 3. The normalized recent family loses the fixed-age bound

For `0<h<=H`, let

    D_h(dt,dz)=(dt/h) integral_(max(0,t-h))^t
                                      (B_s P_(s,t))(dz) ds.

The SAME computation gives

    D_h=k_h m,
    k_h(t,z)=E[N_t-N_(t-h)_+ | t,Z_t=z]/(a h).        (RCD5)

Consequently

    integral k_h^p dm
       <= C_p M H [1+(a h)^(1-p)].                  (RCD6)

For p>1 the available bound diverges as h decreases to zero. Before the
conditional expectation, the normalized recent count has exactly this
order: for t>=h,

    E[(N_t-N_(t-h))^p]/(a h)^p
                         ~ (a h)^(1-p) as h->0.     (RCD7)

The posterior count in (RCD5) may be smaller for a particular observation;
(RCD7) does NOT assert that every observed density diverges. It says that
constant-clock counting alone gives no uniform recent-age Lp payment.
Likewise, the uniform deterministic domination `h D_h<=D` does not survive
normalization at h=0.

The same issue occurs with the exponential age kernel: its count weight
is `a^(-1) integral_0^t h^(-1) exp(-(t-s)/h) dN_s`, whose p-moment has the
same small-h rare-event order. It is not a free bounded observation weight.

## 4. Original birth chronology and limits

If the ordinary law is a finite mixture over its immutable original birth
parameter S, all formulas first hold conditionally on S and then integrate
with its original finite birth measure. Reset marks counted here satisfy
`s>=S`; if an interior ordinary window starts after all births, count only
its qualifying marks. The time-dependent source in (RCD1) is always the
literal parent projection at its actual reset time. It is not replaced by
a receiver built from a spatially averaged or future parent.

A common fixed limiting decoder can be transferred along (RCD3) once an
actual limiting process or a jointly retained counted measure has been
constructed. Weak convergence of unaugmented phase laws alone does not
provide that construction, and it does not transfer a discontinuous
prelimit decoder. One safe compactness formulation retains `D_n` jointly
with `m_n` and the uniform Lp inequality (RCD4): for continuous nonnegative
compact tests, Holder gives a bound by the Lq norm under `m_n`, which passes
to the limit and yields `D<<m` with the same Lp bound. This remains a
FIXED-age statement. Letting h shrink in (RCD6) reintroduces the unbounded
constant, so this argument supplies no source-to-occupation domination at
age zero.

## 5. Relation to inherited geometry

Inherited PSH, blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`, and its
audit `bd1789b58f65f8d11aaa363970c640088774345a`, already prove that singular
spacetime-position occupation has conditional velocity in an affine
hyperplane. Inherited RMG,
`../../2026-11-10-transport/notes/constant_reset_normal_moment_and_occupation_domination_gate.md`,
blob `5188621b5668cbe3586ba082c7e684e6802cf3b1`, applies the unweighted
moment matrix to the full natural law and states the exact source trace
gate. These statements were reread; their primary matrix input was
rechecked in De Philippis--Rindler, arXiv:1601.06543v2, Corollary 1.13,
Remark 1.3, and the proof of Corollary 1.13:
https://arxiv.org/pdf/1601.06543 . No new hyperplane theorem is claimed here.

RCD2--7 quantify one side of that gate. A positive fixed-age descendant
submeasure is dominated by ordinary occupation. Fresh full-dimensional
velocity at the birth instant still need not be a full-dimensional
conditional velocity distribution at a later observed position. The full
even stable channel must enter an additional argument; counting alone
does not exclude a measurable moving hyperplane or a spatial color graph.
