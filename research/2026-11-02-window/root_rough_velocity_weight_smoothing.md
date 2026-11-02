# Quantitative kinetic smoothing with a bounded rough velocity weight

Date: 2026-11-02. Author: `/root`.
Status: new analytic candidate, independent audit requested. The
space-time integrability estimate below is proved directly. Its
ultracontractive consequence assumes an actual conservative Markov
propagator with the displayed energy and contraction properties; its
construction and the local-to-global use are separate obligations.
No unrestricted-kernel Holder theorem is claimed.

## RWS1. Equation and the weighted class

Write `sigma=2s`, with `0<s<1`, and let

    0<b0<=omega(v)<=b1<infinity

be an arbitrary Borel function of velocity alone. Suppose on the whole
space-time that

    (partial_t+v.grad_x)(omega f)=F,
    f in L2_(t,x) H^s_v,  F in L2_(t,x) H^(-s)_v.       (RWS1)

The unknown and source can have compact time support; no velocity
regularity of `omega f` is assumed. There exist `p>2` and `C`, depending
only on `d,s,b0,b1`, such that

    ||f||_Lp(t,x,v)
       <=C [||f||_(L2 Hs)+||F||_(L2 H(-s))].            (RWS2)

The same conclusion holds with transport sign reversed. Constants
below are deliberately nonoptimal. An explicit choice is given in
RWS5. This is a quantitative weighted version of the compactness
mechanism, proved without differentiating the rough weight.

For the proper kernel class `K=A(t,x)B(v)j(w)`, set `omega=1/B`.
The original equation becomes

    T(omega f)=A(t,x)L_j f+omega h.                    (RWS3)

Here `j` is one fixed even stable-comparable density. Since `A` is
independent of velocity, its bounded multiplication preserves the
`H^(-s)_v` estimate of `L_j f`. Also `T omega=0`. These two structural
facts fail for a general amplitude `a(t,x,v)`.

## RWS2. A quantitative averaging estimate, with its frequency proof

First assume `f,g=omega f,F` are supported in a fixed velocity ball.
For a compactly supported `C1` test `psi`, put

    u(t,x)=int psi(v) g(t,x,v)dv.

Let `alpha=1/[2(1+s)]`. Then

    ||u||_(H^alpha(t,x))
       <=C ||psi||_C1 [||g||_L2+||F||_(L2 H(-s))],     (RWS4)

with a constant also depending on the fixed support radius. A smooth
test can first be used throughout; the stated norm bound then extends
by approximation.

To prove it, Fourier transform in `(t,x)` only. At frequency `(tau,xi)`
with `R=|xi|>=1` and `|tau|<=C R`, put `a=tau/R` and `e=xi/R`.
Split the velocity test by a smooth cutoff of
`(a+v.e)/epsilon`, with `0<epsilon<=1`. Cauchy--Schwarz on the resonant
slab gives at most

    C ||psi||_infinity epsilon^(1/2) ||g_hat||_L2v.

On its complement use `i(tau+v.xi)g_hat=F_hat`. The nonresonant test
`psi(1-chi)/(iR(a+v.e))` has `L2` norm at most
`C||psi||_C1 R^(-1)epsilon^(-1/2)` and `H1` norm at most
`C||psi||_C1 R^(-1)epsilon^(-3/2)`. Interpolation gives the `H^s`
norm at most `C||psi||_C1 R^(-1)epsilon^(-s-1/2)`. Duality with
`F_hat` thus bounds the other part. Choose
`epsilon=R^(-1/(1+s))`; both terms are bounded by `C R^(-alpha)`
times their respective norms.

If `|tau|` exceeds a sufficiently large multiple of `|xi|` and one,
the denominator stays bounded below by `c|tau|` on the velocity
support. Direct division gives a stronger `C|tau|^(-1)` estimate.
The remaining bounded frequencies use Cauchy--Schwarz. Squaring and
integrating frequencies proves RWS4. The proof uses only `g in L2`
and the source's negative velocity Sobolev norm.

## RWS3. Recover f from weighted local means

Let `psi_delta` be a nonnegative smooth approximate identity supported
in `B_delta`, `0<delta<=1`, and set

    b_delta(v)=int psi_delta(v-w)omega(w)dw,
    R_delta f(t,x,v)
       =int psi_delta(v-w)omega(w)f(t,x,w)dw/b_delta(v).

Always `b0<=b_delta<=b1`. Weighted Jensen and the fractional translation
bound imply

    ||f-R_delta f||_L2 <=C delta^s ||f||_(L2 Hs).       (RWS5)

Indeed square the weighted average of `f(v)-f(w)`, integrate in `v`,
and use `||f(.+z)-f||_2<=C|z|^s||f||_Hs` before averaging `|z|<=delta`.
This argument does not take derivatives of `omega` or of its reciprocal.

For a velocity-localized `f`, the reconstructed function has support
in a fixed enlarged velocity ball. Apply RWS4 for each output velocity
to the test `psi_delta(v-.)`. Its `C1` norm is at most
`C delta^(-d-1)`. Since `b_delta` is independent of `(t,x)`, division
by it preserves that Sobolev norm. After integration in output velocity,
with the harmless weaker exponent `M=d+2`,

    ||R_delta f||_(L2_v H^alpha_(t,x))
       <=C delta^(-M) K,
    K=||f||_(L2 Hs)+||F||_(L2 H(-s)).                 (RWS6)

Combining RWS5--6 gives for a translation `z` in `(t,x)`, `|z|<=1`,

    ||f(.-z,.)-f||_2
       <=C [delta^s+|z|^alpha delta^(-M)] K.

Choose `delta=|z|^(alpha/(M+s))`. Therefore `f` has a uniformly bounded
`B^r_(2,infinity)` seminorm in `(t,x)`, where

    r=alpha s/(M+s)>0.                               (RWS7)

The difference-quotient characterization then gives
`||f||_(L2_v H^b_(t,x))<=C K` for `b=r/2`. The strict factor one half
ensures integrability at zero translation; no endpoint Besov embedding
is used. Combining this with its `H^s_v` norm gives full isotropic
`H^b` regularity in `(t,x,v)`, since `0<b<s`.

## RWS4. Velocity cells and Galilean coordinates remove the support restriction

Choose a fixed smooth partition into unit velocity cells, with bounded
overlap, uniform derivative bounds, and `sum_i chi_i=1`. Put
`f_i=chi_i f`, `g_i=omega f_i`, `F_i=chi_i F`.
Since `T chi_i=0`, they satisfy exactly `Tg_i=F_i`. Translate each
cell's velocity center to zero and use its own Galilean coordinates
`y=x-v_i t`. The transport remains kinetic with bounded local velocity;
the weight keeps its two bounds and the support constants in RWS2--3
are uniform. Galilean transformations preserve every `Lp` norm and
the `L2_(t,x)H^(+/-s)_v` norms used for that fixed cell.

The standard localization bounds here follow directly from finite
overlap and the fractional difference quotient:

    sum_i ||chi_i f||_(L2 Hs)^2 <=C||f||_(L2 Hs)^2,
    sum_i ||chi_i F||_(L2 H(-s))^2
                                   <=C||F||_(L2 H(-s))^2.     (RWS8)

For the negative-order inequality use duality with the bounded synthesis
map `(phi_i)->sum_i chi_i phi_i` from `ell2(H^s)` to `H^s`. Its local
part uses bounded overlap and uniformly bounded cutoff derivatives;
the part with velocity separation greater than one is bounded by the
integrable fractional kernel and the squared `L2` norm. This also
proves the positive-order inequality and does not require local
representatives of the distribution `F`.

Let `N=2d+1` and `p=2N/(N-2b)>2`, with `b` from RWS7. Sobolev's
inequality in each cell's full `(t,y,v)` variables gives
`||f_i||_p<=C K_i`. Bounded overlap and `p>=2` yield

    ||f||_p^p <=C sum_i ||f_i||_p^p
               <=C (sum_i K_i^2)^(p/2).

RWS8 proves RWS2 on the whole phase space. No common global time/space
Sobolev norm after different Galilean transformations is asserted or
needed; only their invariant `Lp` conclusions are summed.

## RWS5. Conditional consequence for the actual linear propagator

Suppose the homogeneous equation RWS3 has a conservative positive
evolution `U(t,s)` on `L^q(dmu)`, `dmu=omega(v)dx dv`, with:

1. contraction in every `L^q(dmu)`, `1<=q<=infinity`;
2. the exact energy inequality

       ||f(t)||_(L2mu)^2
          +2 int_s^t int A(r,x) E_j(f(r,x,.)) dx dr
          <=||f(s)||_(L2mu)^2;

3. the equation in distributions, the ordinary composition law, and
   the analogous properties for its time-reversed adjoint.

These are the natural weighted symmetric-collision/antisymmetric-
transport properties. They are assumptions in THIS consequence, not
a substitute for constructing the evolution for merely Borel factors.
All constants can depend on the positive bounds of `A,omega,j`.

Let `0<t-s=tau<=1`. Apply RWS2 to a smooth time cutoff of `f` supported
in `(s,t)` and equal to one on its middle quarter. Its source is
`theta A L_j f+theta' omega f`. The stable quadratic form controls
`||L_j f||_H(-s)` by its energy, while `|theta'|<=C/tau` gives

    ||theta f||_Lp(t,x,v)
          <=C tau^(-1/2)||f(s)||_(L2mu).             (RWS9)

The `L2` part of the `H^s` norm costs at most `C tau^(1/2)||f(s)||_2`
and is included. There is a time in that middle quarter with

    ||f(r)||_(Lpmu)
       <=C tau^(-gamma)||f(s)||_(L2mu),
    gamma=1/2+1/p.

The `Lp` contraction propagates this bound to `t`. Consequently
`||U(t,s)||_(2->p)<=C tau^(-gamma)` uniformly over the factors.

Set `kappa=p/2>1`. Interpolation with the `Linf` contraction gives

    ||U(t,s)||_(q->kappa q)
                  <=(C tau^(-gamma))^(2/q),  q>=2.

Compose on geometrically decreasing successive time intervals of
total length `tau`, with exponents `q_j=2 kappa^j`. Both
`sum_j kappa^(-j)` and `sum_j j kappa^(-j)` converge. Passage to the
endpoint, using weak `L2` continuity and then `q_j` tending to infinity,
therefore gives some finite structural `Gamma` and `C` with

    ||U(t,s)||_(2->infinity)<=C tau^(-Gamma).          (RWS10)

The time-reversed adjoint has the reversed transport sign and the same
weighted energy structure. Applying RWS10 to it and dualizing gives
`L1->L2`; composition at the midpoint gives

    ||U(t,s)||_(1->infinity)<=C tau^(-2 Gamma).        (RWS11)

No sharp kinetic scaling exponent is claimed. The small positive gain
is sufficient for this iteration, and no averaging estimate for a
nonlinear subsolution defect was used.

## RWS6. Unpaid interfaces and current scope

RWS2 is a linear integrability gain for `T(omega f)=F`. It allows
arbitrary measurable `A(t,x)` in RWS3, which is more general than one
affine spacetime argument, but keeps a factor depending only on velocity
and a fixed translation-invariant even profile.

The conditional smoothing consequence still needs an actual evolution
construction with the listed properties at the full Borel regularity.
For local Holder regularity, one must additionally pay the conversion
of global smoothing to an interior point-to-measure estimate and then
the oscillation argument with its real exterior tails. Velocity
localization has a fractional commutator; for `sigma>=1` its pointwise
bound does NOT follow merely from boundedness of `f`. Treating that
commutator as an `Linf` source would be an unjustified shortcut.

The companion weighted compactness/rigidity investigation is therefore
still substantive. Neither this note nor the proper-class construction
settles the saved unrestricted target.
