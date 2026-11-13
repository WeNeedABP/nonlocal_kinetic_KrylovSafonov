# Native additive channels at every small scale have uniform normalized harmonic fidelity

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: SAC. Version 1, frozen candidate; independent audit requested.
Scope: a genuine family of marked channels inside ONE unchanged natural
law, with linear fidelity uniformly in the channel scale and source age.
No source-current sign or target Holder theorem is claimed.

## SAC1. Exact sources and setting

Use NLA v2, blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, on its
same full q_s natural law, with genuine first-source product start,
observed birth time S, immutable binary I, g=epsilon r, and r(v)
proportional to <v>^(-m), m=d+sigma. The original initial receiver is
r_0=r, hence the natural initial receiver is eta=rg/int rg.

Other exact inputs:

- GSM v2 56bc611c05c4d75045a0b37a1f0ff2e354fced1a and root audit
  e3d268529c3fbc7d441cb5040415586d7461d2a2.
- CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e, at
  research/2026-11-10-transport/notes/
  native_count_weighted_fold_and_uniform_mixture_fidelity.md.
- CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d, including its
  true receiving exits and E O_j^2 <= C alpha^2+o_j(1).
- NLA's classical U and reward Y, satisfying GU=0 before T1 and
  |U_t-I|=E[|Y-I| | F_t] on that pre-reward interval.

All q_s tails, its natural canonical drift, every companion mark,
and the actual unstopped continuations are retained. The field U
does not change with the channel scale introduced below. Constants
contain no individual derivative norm of W_j or U.

Write d_j=alpha+o_j(1)+epsilon_j, where epsilon_j is NLA's bounded
reward-smoothing error. The native order is alpha fixed, then j.
The new estimates are uniform in each scale and source age, so a
subsequent diagonal in these parameters does not invoke a hidden
classical derivative bound.

## SAC2. Exact constant-rate additive channels under the natural law

Choose an even probability density Gamma on R^d with

    Gamma(y)=c_G <y>^(-2m),
    Gamma_l(w)=l^(-d)Gamma(w/l),     0<l<=1.

One can also use a smooth compact even density, but the displayed
Student choice gives global relative first and second scores at
the intended scale. Put

    kappa_l=c_* l^(-sigma).                               (SAC1)

Take the structural prefactor c_*>0 sufficiently small. In the
ORIGINAL even q_s row reserve the channel with density

    C_l(v,w)
      =kappa_l Gamma_l(w) g(v)
          [1/g(v+w)+1/g(v-w)].                            (SAC2)

This is even in w. Since

    g(v)/g(v+/-w) <= C <w>^m,

and, uniformly in 0<l<=1,

    l^(-d-sigma) <w/l>^(-2m)<w>^m
                                      <= C |w|^(-d-sigma), (SAC3)

C_l is below a fixed structural fraction of the physical lower
row. To check SAC3, set u=|w|/l and use <lu><=<u>; the ratio to
|w|^(-m) is bounded by u^m<u>^(-m). The preexisting product source
can be reserved at the same time by dividing the lower-row margin
before choosing epsilon and c_*.

The original total intensity obeys

    a_l(v)=int C_l(v,w)dw <= C kappa_l,                    (SAC4)

because Gamma has finite m-th moment: 2m>d+m.

Under the SAME natural transformation, SAC2 becomes

    C_l^g(v,w)
      =kappa_l Gamma_l(w)
           [1+g(v+w)/g(v-w)].                             (SAC5)

Mark its FIRST branch. It is exactly the state-independent
additive channel

    v -> v+w,   w~Gamma_l,   rate kappa_l.                 (SAC6)

The other branch remains in the actual physical row. The total
natural marked-even intensity is also at most C kappa_l, since
g(v+w)/g(v-w)<=C<2w>^m. No Girsanov change, deletion of small
marks, or compensating velocity drift is introduced by this
designation.

A separate marking is chosen for each l. This does not claim that
uncountably many channels of full strength coexist disjointly.
For a finite or probability mixture of scales, the corresponding
averaged marking can instead be reserved within the same margin.

## SAC3. Uniform original count estimates

First take scales with kappa=kappa_l>=1. Let M_t count BOTH
original even branches, stopped at the exact native stopping time

    tau=tau_box cap tau_gray,

including a marked jump that causes exit. Its continuation through
H still has intensity at most C kappa. Hence for every fixed p>=1,

    E (M_H/kappa)^p <= C_p.                               (SAC7)

For integer p this follows from the counting-process product
formula and intensity domination by a Poisson clock of rate
C kappa; other p follow by interpolation. No independence of M
from the physical path is asserted.

Let f=clip W and G_i=|f-I|. Since I is binary, even pairing gives
the exact identity

    int C_l(v,w)G_i(v+w)dw
       =a_l(v)G_i(v)+(1-2I)L_(C_l)f(v).                   (SAC8)

Domination of C_l by the native row and SAC4 imply

    int C_l G_i(receiving)
       <= C kappa G_i + C A_f.                            (SAC9)

Thus its unweighted true receiving deficit over the stopped strip
is <=C kappa[alpha+o_j(1)]. This estimate includes every large
Student receiver.

Apply CWF's stopped product formula to M times the folded height
H_W. The selected source term is the actual receiving H_W, bounded
above by G_i(receiving). The negative terminal contribution is
bounded by M_H O_j. SAC7 and the SHARP overshoot estimate give

    E M_H O_j <= C kappa[alpha+o_j(1)].

The deterministic native forcing contributes at most
C kappa(h_j+alpha^2). Consequently,

    E int M_-dK <= C kappa[alpha+o_j(1)],                 (SAC10)
    E int_0^tau M_t(A_W+|TW|)dt
       + E int M_-d|B_W|
                               <= C kappa[alpha+o_j(1)].

The two convex clipping products are exactly CWF9 with M in place
of its old product count. Their receiving clipping terms have the
same favorable signs. Therefore

    E int_0^tau M_t A_f dt
       + E int M_-d|B_f|
                               <= C kappa[alpha+o_j(1)].  (SAC11)

The product with the affine binary error and SAC9 then yields

    sup_(t<=H) E[M_(t cap tau)|f_(t cap tau)-I|]
                               <= C kappa[alpha+o_j(1)].  (SAC12)

Finally, apply the old FIXED product-channel pairing, now multiplied
by M. Its fixed rate, SAC11 and SAC12 give

    E int_0^tau M_t int J(V_t,dy)|f(t,X_t,y)-I|dt
                               <= C kappa[alpha+o_j(1)].  (SAC13)

These statements are about the same original row and its old
compensators. Localization is removed precisely as in CWF:
M_H O_j is integrable, the positive receiver majorant is SAC9,
and favorable clipping terms are discarded only with their actual
signs.

## SAC4. Gray exit, original exit, and natural endpoint-g transfer

At gray exit, H_W>=1/4, while the terminal negative contribution
is bounded by O_j. The folded product used for SAC10 also gives

    E[M_tau 1_gray] <= C kappa[alpha+o_j(1)].

The expected later count is at most C kappa H, conditionally at
tau. Since P(gray)<=C alpha+o_j(1),

    E[(M_H/kappa)1_gray] <= C alpha+o_j(1).                (SAC14)

For the original box exit, SAC7 and its inherited probability
error give

    E[(M_H/kappa)1_(tau_box<=H)] = o_j(1),                (SAC15)

uniformly in l. The true exit and its actual receiving jump have
not been replaced.

Now apply NLA's exact bounded whole-prefix product-start density,
retaining its endpoint g(V_t). The pointwise inequality

    g(v)|theta_j(t,x)-I|
       <= C int J(v,dy)|f(t,x,y)-I|

combined with SAC13 yields the normalized counted spatial fidelity.
The full continued natural count N_l of the retained constant
branch is at most the continued total even count M. SAC14--15
handle the stopped complements. Thus

    E^g int_S^H (1+N_l(t)/kappa_l)
                     |theta_j(t,X_t)-I|dt
                               <= C alpha+o_j(1).        (SAC16)

For the genuine first-source family, its multiplicity is at most
one and its postbirth count is bounded by the full count. The
same restrictions and its fixed positive-mass normalization used
in NLA therefore preserve SAC16. Birth S is still observed.

For kappa_l<1, the identical proof uses 1+kappa_l in SAC7--16.
Since this occurs only in a fixed structural range of l, replacing
N/kappa by N/(1+kappa) and then using kappa bounded below in that
range changes only a structural constant. We keep kappa>=1 in
subsequent displays for clarity.

## SAC5. One harmonic U, final counts, and every source age

N_l has deterministic compensator kappa_l(t-S) under the natural
law. Conditional expected future counts are therefore exactly
kappa_l(H-t), even though future paths depend on these events.
With NLA's Y=int a(t)theta_tilde_j(t,X_t)dt, binary affinity,
SAC16 and bounded smoothing error imply

    E^g[(1+N_l(H)/kappa_l)|Y-I|] <= C d_j.                 (SAC17)

Before reward support, NLA's SAME classical U satisfies

    |U_t-I|=E[|Y-I| | F_t].

For h>0 define the actual seeded recent weight at elapsed age c:

    L_(l,h)(c)=exp(-c/h)
        +(kappa_l h)^(-1)
             sum_(S<R<=S+c) exp[-(S+c-R)/h].               (SAC18)

The sum uses the genuine additive marks and all their full future
continuations. It does not use free-flight descendants. Its
conditional color masses equal their ordinary masses because
the retained channel has deterministic rate.

Tonelli and the adapted harmonic identity give the exact equality

    E int L_(l,h)(c)|U_(S+c)-I|dc
      =E[|Y-I| int L_(l,h)(c)dc].

On any pre-reward interval with h<=1,

    int L_(l,h)(c)dc <= h+N_l(H)/kappa_l.

Consequently

    E int L_(l,h)(c)|U_(S+c)-I|dc <= C d_j               (SAC19)

uniformly in BOTH 0<l<=1 and 0<h<=1. No supremum logarithm, age
factor 1/h, or alpha-power loss occurs.

Optional conditioning also gives literal receiver fidelity:

    kappa_l^(-1)
      E sum_(R<=T1, marked) |U(R,X_R,V_R)-I|
         =kappa_l^(-1)E[N_l(T1)|Y-I|] <= C d_j.           (SAC20)

Every receiving value is the actual postjump value, including
tail receivers; no velocity cutoff is imposed.

## SAC6. Full harmonic jump energy with normalized counts

Put G=U-I before T1. It is a bounded martingale with its full actual
natural predictable jump-energy density Gamma_Q U. The ordinary
energy is already <=C d_j.

The product N_l G^2 has receiving term G_receiver^2 dN_l, which is
nonnegative. Its expected terminal value is bounded by

    E[N_l(T1)G_(T1)^2]
       <=E[N_l(T1)|Y-I|] <= C kappa_l d_j.

It follows that

    E int_S^T1 [N_l(t)/kappa_l] Gamma_Q U(t,Z_t)dt
                                                <= C d_j, (SAC21)

and the normalized sum of full future energies starting at marked
births is also <=C d_j:

    kappa_l^(-1) E sum_(R<=T1)
         int_R^T1 Gamma_Q U(t,Z_t)dt <= C d_j.             (SAC22)

For SAC22 use Tonelli and N_l(t) counting those earlier births;
equivalently use the same martingale square identity at each
actual birth. These are cumulative/future energy statements.
They do not imply a uniform bound for the instantaneous
L_(l,h)-weighted energy density: the elementary age-kernel bound
there still costs 1/h.

## SAC7. Exact scope for a scale-dependent current test

The instantaneous receiving prior of SAC6 is exactly velocity
convolution by Gamma_l:

    B_(l,i)(t,dx,dv)
       =int mu_i(t,dx,dv-w) Gamma_l(w)dw.                 (SAC23)

The source does not change X or I. On the scalar ballistic
observation X+tau V+independent copy, its added velocity convolution
has spatial scale tau l. Its birth posterior has the corresponding
relative score bounds from Gamma_l. SAC19--22 give new uniform
native inputs for ACTUAL recent descendants at these varying
scales. They do not propagate the birth score bounds to positive
age.

The count clock has variance of order (kappa_l h)^(-1), so making
the recent weight close to one requires kappa_l h large. At the
native coupled scale l comparable to tau^(1/sigma), this conflicts
with a vanishing short-age ratio h/tau. A useful proof must retain
a signed source/current identity or an additional energy argument;
the two crude approximation bounds alone do not close.

Moreover, when l is varied in a ballistic observation, the fresh
additive velocity creates a genuine dilation term. For an
instantaneous prior with an independent Y~Gamma,

    O=X_(L-tau)+tau V_(L-tau)+tau l Y+copy_tau,

parent transport cancels V but leaves the tau l Y derivative.
Its contribution to reverse-age risk is exactly
(l/tau) partial_l Risk. A logarithmic mixture in l therefore has
both its moving-endpoint terms and the upper dilation boundary.
Discarding that boundary would alter the actual observation.

SAC supplies a uniformly paid same-law family for testing this
remaining scale/current gate. It does not itself establish its
favorable sign, spatial occupation regularity, or the target.
