# A periodized true-entropy current with a paid common unnoised logit

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **PES31**, version 1.
Status: complete proposed original-law reduction; independent audit
requested. The integrated spatial covariance sign remains open.

Periodizing ONLY the observer output makes its two tagged populations
uniformly positive everywhere on a fixed output torus. On OES's
original-only-box law there is no nonvanishing added receiver to be
multiplied by the resulting finite inverse-population constant. A slow
diagonal therefore pays a COMMON TRUE logarithmic material test at
every order. The fine classifier uses one source radius, while the
decoder-error estimate uses a different, much larger radius.

The physical state, row, immutable bit, native field, and all physical
marks stay unperiodized. The period is fixed throughout each complete
stage, for every physical time and every observation horizon. This is
not a passage of the unperiodized common-logit estimate through a
limit, and it does not prove the surviving signed-current gate.

## 1. Exact inputs and original experiment

Use the original CPB/NFC even law, stopped only at its true classical
box exit tau_j. Let mu_i(t) be its live immutable-tag populations.
There is no fold, branch, fixed-velocity, or entropy-clock stop, and
no carried feature. Exact inputs are:

- CPB v2, `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
- RSD31 v2, `7b16e55cb77dec90364c72eb79e4cc06d76b359c`;
- FSO31 v3, `886f185b8dce8a461e410146edb7e2fae466f03c`;
- NUS31 v1, `2278621ded344fc5c70cff66594ce163b0b58183`;
- OES31 v2, `7a0e0fe823b11deef7f60e57adfbed7641a76e51`.

Periodization of observers and currents is an established device in
the repository's earlier joint-frame work. The proof below is
self-contained for the full-stable Shannon observer. Its new use is
the globally positive periodic populations together with OES's law
having no added physical receivers and a two-source-radius diagonal.
The static no-killing classifier is inherited as recorded in SDS/OES.

Fix a finite strip and `0<beta<sigma`. OES1--2 give a uniform actual
phase beta-moment, positive masses for both tags, and for RSD's one
spatial decoder g the original error bound

    e(t)=sum_i integral |g(t,x)-i|dmu_i(t,z),
    integral e(t)dt<=C_M alpha+C M^(-beta)+o_j(1).          (PES1)

M is an analytical radius only. It never changes mu_i or q. Choose a
good deterministic base t_0 in a fixed early interval using PES1.
All coarse ages stay in a fixed positive interval. Tag masses and the
fixed tight tagged core remain uniformly positive for sufficiently
large j, as in OES.

## 2. Exact full-stable periodization

Let P_len be a fixed scalar period larger than a structural constant
depending on the maximal age H_0. On the torus
`Q_(P_len)=R^(2d)/(P_len Z^(2d))`, set

    K_(r,P_len)(y)=sum_(k in Z^(2d)) K_r(y+k P_len).       (PES2)

This is a probability density: it is the law of the SAME full-stable
observer output reduced modulo P_len in each coordinate. Write

    Q=d(1+2/sigma),  p=2(d+sigma),  A=d+2sigma+2,
    B_0=A+Q+1,  ell(r)=1+log(H_0/r).

The exact bounds needed below are

    c(1+P_len)^(-p)r^A <= K_(r,P_len)(y) <= C r^(-Q),
    integral_(Q_(P_len)) |L_(q,D_r)K_(r,P_len)|dy <= C/r,
    ||L_(q,D_r)K_(r,P_len)||_infinity <= C r^(-Q-1),     (PES3)

uniformly for every even mark row bounded by a fixed constant,
`0<r<=H_0`, and every translate of the kernel. Here `D_rw=(rw,w)`.
Constants in the upper bounds are independent of P_len above its
structural lower threshold.

For the lower bound choose the nearest lattice representative of y,
whose norm is at most C_d P_len, and use the full-stable polynomial
lower bound from RWT/FSO. For the upper bound, FSO's scaled relative
first derivatives imply fixed comparability on an anisotropic ball
of volume `c r^Q` about each lattice translate. These balls are
disjoint when the period exceeds the fixed maximal-age threshold.
Their K_r masses sum to at most one, giving `K_(r,P_len)<=C r^(-Q)`.

All relative first and second scaled spatial derivatives pass to the
positive sum. For marks below `r^(1/sigma)`, sum the absolute paired
kernel increments using the relative second derivative. For larger
marks, use the two translated positive periodic kernels and their
uniform upper bound. This proves the supremum generator bound in
PES3. Its L1 version also follows directly by summing over the torus
and comparing with the whole-space absolute paired kernel integral.

These same estimates justify differentiating the sum at positive
age and retain the exact shape identity

              partial_r K_(r,P_len)=a L_(D_r)K_(r,P_len).  (PES4)

The period is constant in r; no moving-period derivative is omitted.
All infinite original mark tails remain in PES3--4.

## 3. True periodic populations and exact entropy current

Define on Q_(P_len)

    P_i^per(t,y)=integral K_(r,P_len)(y-Xi_r z)dmu_i(t,z),
    P^per=P_0^per+P_1^per,  u^per=P_1^per/P^per,
    E^per(t,r)=integral_(Q_(P_len)) P^per H(u^per)dy.     (PES5)

The physical chart `Xi_r(x,v)=(x+rv,v)` is unchanged. The lower
bound in PES3 applies to EVERY source translation, using only total
tagged mass. Thus

    P_i^per>=c(1+P_len)^(-p)r^A,
    P^per<=C r^(-Q),
    0<=-log(P_i^per/P^per)<=C[1+log(1+P_len)+ell(r)].      (PES6)

For a physical mark w keep the ORIGINAL numerator

    N_i^w=integral K_(r,P_len)(y-Xi_r z)q(t,z,w)dmu_i(z),
    N=N_0+N_1,  W^w=N_1-u^per N.

All output translations are torus translations by D_rw. With
`l=log(P_0^per/P_1^per)`, put

    D_q^per=integral integral N KL(Ber(u^per)||Ber(u'^per))dy nu(dw),
    X_log^per=(1/2)integral integral W^w delta_w^2 l dy nu(dw),
    D_copy^per=integral integral a P^per
                       KL(Ber(u^per)||Ber(u'^per))dy nu(dw).

Translation invariance of torus measure gives the same exact Shannon
algebra as NUS, now with no output boundary:

    dE^per=[X_log^per+D_q^per-D_copy^per]dt-dR_rec^per,
    0<=D_copy^per<=D_q^per/8.                              (PES7)

Relative derivatives give the small-mark quadratic bounds, and PES6
bounds the remaining mark tail. Thus these full-mark integrals are
finite at each positive age floor. The physical q and its receiving
values are never replaced by periodic coefficients.

At a true classical-box removal the finite entropy secant uses the
post-removal tagged populations. Their masses remain bounded below.
PES6 bounds that secant at EVERY literal receiving phase point,
including a far velocity overshoot. At fixed P_len and age floor,
its complete horizon integral tends to zero as j tends to infinity.
Alternatively integrate the logarithmic age first to obtain a bound
`C[1+log(1+P_len)]P(tau_j<=H)`. There are no other receivers.

## 4. A common TRUE logarithmic material test is paid

Let either original tag carry any fixed linear combination of
`beta_0=-log(1-u^per)` and `beta_1=-log u^per`. In particular both
may carry the SAME true logit `l=beta_1-beta_0`. Let phi_i^T be the
K_(r,P_len) backprojection of that periodic test.

The unweighted population identity is

    dP_i^per=A_i^per dt-dR_i^per,
    A_i^per=integral dmu_i
       (L_(q(z,.),D_r)-L_(a,D_r))K_(r,P_len)(y-Xi_rz).

PES3 and PES6 give globally on the output torus

    |A_i^per|<=C r^(-Q-1),
    |partial_t beta_i|_regular,
    |partial_t l|_regular
                       <=C(1+P_len)^p r^(-B_0).         (PES8)

There is no cross-tag ratio left unbounded on this compact output.
This estimate does not use the false whole-space relative endpoint
generator bound ruled out by EGM31.

Since `e_i=g-i` has no physical velocity jump, the original product
identity is

    B(e_i phi_i)=phi_i Tg+e_i B phi_i.                    (PES9)

The moving-test part is paid by PES8 and the original e(t): horizon
Fubini gives `C(1+P_len)^p r_f^(-(B_0-1)) integral e`.
At a source-freezing step, PES3 and PES6 give
`|B phi_i|_frozen<=C[1+log(1+P_len)+ell(r)]/r`.
The good base and averaged fine error faces have the same finite
value bound. Their total, and the frozen-kernel part, cost at most
`C[1+log(1+P_len)+ell(r_f)]^2 integral e`.

For population-removal atoms, interpolate the actual removed tagged
mass. The lower bound in PES6 holds throughout the interpolation
using the post-removal mass. The full score secant is therefore
bounded by `C(P_len,r_f)` times the true removed mass. The product's
literal receiving face has the same finite-stage bound. Both vanish
in the original classical passage. No new source or carried-feature
cross is present.

Consequently, for the common TRUE logit as well as the stated score
combinations,

    |integral_J integral sum_i integral phi_i^T Tg dmu_i dt dT|
      <=C B_(P_len,r_f)[C_M alpha+C M^(-beta)]+o_j(1),

    B_(P_len,r_f)=(1+P_len)^p r_f^(-(B_0-1))
                    +[1+log(1+P_len)+ell(r_f)]^2.         (PES10)

All parameters are fixed before j tends to infinity. The absolute
value is outside the signed integral. The conclusion concerns this
periodized observer and makes no unproved assertion about the
unperiodized common-logit trace.

## 5. Full-mark raw spatial replacement

Replace only I by g in W^w, retaining u^per and every production.
For small marks the relative derivatives of each P_i^per give
`|delta_w^2 l|<=C |w|^2 r^(-2/sigma)`. For larger marks use PES6.
The conditional covariance difference is at most twice q_1 times
the conditional absolute error. Pairing first and horizon Fubini give

    integral_J integral |X_log^per-X_(log,g)^per|dt dT
      <=C[(1+log(1+P_len))ell(r_f)+ell(r_f)^2]
                                [C_M alpha+C M^(-beta)]+o_j(1).
                                                               (PES11)

This retains every physical mark and needs neither a source-log moment
nor a label-noise parameter. It is included in the larger multiplier
used in PES10.

## 6. Fine no-wrap flag and independent analytical source radii

Take `r_n downarrow 0`, and choose any `M_(fine,n) to infinity`.
Set

    L_n=(16 sigma)^(-1)log(1/r_n),
    R_(noise,n)=r_n^(-1/(2 sigma)),
    P_n>=C_H(1+M_(fine,n)),                               (PES12)

with the last constant large enough that all free-chart sources
`|z|<=M_(fine,n)`, plus central observer noises at age r_n, lie
strictly inside one fundamental output cube. P_n is then held fixed
throughout the WHOLE nth current, for all t and T.

In the STATIC fine classifier flag: (i) `|z|>M_(fine,n)`;
(ii) `|f_j-I|>alpha L_n`; or (iii) noncentral observer noise.
At each fixed n, use the sharp classical approximation only on this
fixed phase compact, then take j to infinity. Good opposite sources
have separation at least `c r_n^(1/(4 sigma))`, whereas matching
central unwrapped outputs would imply distance at most
`C r_n^(1/(2 sigma))`. The period choice ensures that equality of
their periodic outputs would also be equality of these unwrapped
outputs. Thus the good outputs determine the bit.

The full bad mass is at most

    d_n=C/L_n+C M_(fine,n)^(-beta)+C r_n^(beta/(2 sigma))+o_j(1).

SDS's binary bad-flag chain rule yields

                     E^per(T-r_n,r_n)<=C d_n log(e/d_n)+o_j(1),
                                                               (PES13)

which tends to zero. None of the flagged source mass is removed from
the law. At the coarse face periodizing an output is deterministic
garbling, so its conditional bit entropy is at least the unwrapped
coarse entropy. The original fixed tagged core therefore gives a
positive coarse gap uniform in n and P_n.

After P_n and r_n are fixed, choose a DIFFERENT analytical radius
`M_(work,n)` so large that

             C B_(P_n,r_n) M_(work,n)^(-beta)<=1/n.

There is no requirement that M_(work,n) fit inside the period.
It is used only for the global decoder-error estimate PES1; the
no-wrap classifier uses M_(fine,n). Finally choose native alpha_n
down to zero so small that

    alpha_n L_n<=1/n,
    C B_(P_n,r_n) C_(M_(work,n)) alpha_n<=1/n.             (PES14)

Take the classical j limit FIRST at each fixed nth stage, then let
n tend to infinity. This order pays PES10--11 without any assumed
polynomial growth of the compact decoder constants. Using one radius
for both purposes would create an unjustified competition between
the period's lower-bound constant and the native source tail.

## 7. Complete remaining gate

The exact periodic true-Shannon current is PES7. The same original
physical population supplies every stage. Along PES12--14 its coarse
gap is positive, its fine entropy vanishes, its only true classical
box receipts vanish, its raw spatial replacement vanishes, and its
COMMON unnoised logarithmic material test is paid by PES10.
There is no label-noise or de-noising term.

A sufficient unresolved estimate is

    liminf_(n to infinity) liminf_(j to infinity)
       integral_J integral_(t_0)^(T-r_n)
        [X_(log,g)^(per,P_n)+(7/8)D_q^(per,P_n)]dt dT >=0.
                                                               (PES15)

The exact copy production may be retained instead of the 7/8 bound.
If PES15 were proved, PES7 and its two faces would give the desired
native contradiction. PES15 has NOT been proved. No native curvature
reserve is added to this unweighted identity, and the paid weak Tg
term is not confused with absolute material variation or an off-law
free-characteristic trace.

This is a different exact observer gate from the unperiodized OES
gate. No convergence of their signed currents, or of their common
material tests, is asserted by sending the period to infinity.
