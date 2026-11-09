# A positive smooth source pays the same-population receiving refit

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: SCS.
Status: **auxiliary actual-law construction, exact cancellation and
coercive source estimate; independent audit requested.**
The unsmoothed original core/tail current remains uncontrolled.

The starting observation is the signed smooth-tensor current discussed
with `/root/paired_trace`: relative receiving scores bound a second
derivative tested against the TRUE receiving error. This note realizes
the smoothed subtraction as a positive actual source. Its source error
then pays the receiving refit to its own smooth birth posterior.

## 1. Additive kernel facts and exact physical setup

Let `p_H` be the centered isotropic sigma-stable probability density
with Fourier transform `exp(-H^sigma |xi|^sigma)`. For `m=0,...,4`,

    |D^m p_H(z)|<=C_m H^(-m)p_H(z),
    p_H(z)<=C H^sigma |z|^(-d-sigma).                (SCS1)

Its first relative derivative also compares `p_H(z+y)` with `p_H(z)`
uniformly when `|y|<=H`. These are additive-kernel estimates only.

Primary-source check made for this note: Hou--Zhang,
https://arxiv.org/html/2410.18614v2, Theorem 1.1 and equations
(1.2), (1.13)--(1.14), were inspected on 2026-11-09. The arbitrary
derivative orders in that theorem, integrated over position in the
constant isotropic case, give the velocity-marginal estimates used
here. No state-dependent physical heat-kernel statement is imported.

Start with the same actual raw TSC law as MAS, with original predictable
even multiplier `k`, structural interval `[lambda_*,Lambda_*]`, and
immutable tag `I`. The original law has already been realized. All
new channels will be marked from its actual jumps.

Fix a core radius `R>0`, a broadening factor `B>=2`, and

    H=B R,
    a_(R,H)=R^(2-sigma)H^(-2).                      (SCS2)

The letter `H` here denotes a velocity width, not a copy horizon.
Write `H_c` for an upper copy horizon below.

## 2. The signed smooth-core kernel is small in stable-row norm

For a bounded even mark multiplier `q`, define

    r[q](z)=L_(q,<=R) p_H(z)
           =(1/2)int_(|w|<=R) delta_w^2 p_H(z)q(w)nu(dw).
                                                               (SCS3)

It is even, integrable and has integral zero. Taylor's integral
remainder, SCS1, and relative moderation over `|w|<=R<=H/2` give

    |D_z^m r[q](z)|
       <=C_m ||q||_infinity a_(R,H)H^(-m)p_H(z),
       m=0,1,2.                                    (SCS4)

In particular,

    ||r[q]/nu||_infinity
       <=C ||q||_infinity B^(sigma-2).              (SCS5)

The division means multiplication by `|z|^(d+sigma)` away from zero.
Both the full stable tail and the small marks are included. The zero
mass follows from Fubini: the integral of every second difference of
`p_H` is zero, and its absolute integral is at most `C|w|^2/H^2`.

For any actual incoming population rho retaining the row history,
the signed receiving measure formed with `r[q]` is exactly

    R_i=(L_(q,<=R)^*rho_i)*_v p_H
       =div_v div_v(J_R[q;rho]^i *_v p_H).           (SCS6)

This is an averaged incoming-row identity, not an assertion that a
state-dependent operator commutes with convolution. In SCS3 the
operator acts on the ADDITIVE kernel for each fixed incoming history;
averaging afterwards gives SCS6 by the JSF segment identity.

## 3. A positive smooth constant-rate channel

Choose a sufficiently small structural constant `c_f>0` and set

    f=c_f lambda_* H^(-sigma).                      (SCS7)

For the candidate class `lambda_*<=q<=2Lambda_*`, put

    kappa_sm=2C_0 Lambda_* a_(R,H),
    delta=kappa_sm/f
          <=C (Lambda_*/lambda_*)B^(sigma-2),        (SCS8)

where `C_0` is the constant from SCS4 for `m=0`. Choose `B` sufficiently
large, in terms of the structural interval and `d,sigma`, that
`delta<=1/2` and all small-row conditions below hold.

Define the source density

    h[q](z)=f p_H(z)-r[q](z).                       (SCS9)

Then, for every candidate q,

    (1-delta)f p_H<=h[q]<=(1+delta)f p_H,
    int h[q]=f,
    |D^m h[q]|<=C_m H^(-m)h[q],   m=1,2.            (SCS10)

Thus this is a positive, even, constant-total-rate smooth receiving
channel, despite the possibly measurable and history-dependent q.
The derivatives fall on the additive kernel, not on q.

By first choosing `c_f` sufficiently small, then `B` sufficiently
large, SCS1 and SCS5 ensure

    0<=h[q](z)<=lambda_* nu(z)/2.                   (SCS11)

The same choices make the operator norm in SCS5 less than `1/2`.
The source has the FULL stable receiving tail. No finite receiving
cutoff has been made.

## 4. A contraction makes this the source of the complete actual row

Fix `0<omega<=1`. Solve, separately at every actual physical
prehistory, the mark-space equation

    q=k+omega h[q]/nu
      =k+omega f p_H/nu-omega r[q]/nu.              (SCS12)

The map on the right is a contraction on the closed class
`lambda_*<=q<=2Lambda_*`: SCS5 bounds its difference by
`C omega B^(sigma-2)||q-q'||_infinity`, while SCS10--11 show that it
maps that class to itself. Starting from `q=k` yields the unique
predictable even fixed point. It obeys

    k<=q<=Lambda_*+lambda_*/2,
    h[q]<=K/2.                                     (SCS13)

Consequently `h[q]` is a genuine channel of the ORIGINAL actual law.
Its count `N_h` has deterministic compensator `f dt`, in the filtration
retaining the tag and original history. Use the stochastic exponential

    W_t=exp(-omega f t)(1+omega)^(N_h(t)).           (SCS14)

On every finite horizon it is a true positive martingale, and its
diagonal/ordinary tilted law has complete jump multiplier

    k+omega h[q]/nu=q.

No physical future is replaced. The new law is obtained by an actual
finite-channel change of measure. Since the profile is independent of
the copy horizon, this defines one consistent actual law on successive
finite physical horizons.

For clarity, its variation need not be small:

    W_t>=exp(-omega f t),
    E|W_t-1|^2=exp(omega^2 f t)-1.                  (SCS15)

The factors involving `f t` are retained. The native estimates below
come instead from the direct strict TSC drift, not a claim that SCS15
is uniform as R decreases.

SCS13 and MAS20 show that the raw TSC compensator retains at least
half of its original full-curvature margin. Thus on this complete
actual q law, the raw, clipped variation, full bracket, and full
absolute-curvature budgets are bounded by `C D_alpha(T)`, with the
same explicit all-horizon dependence and a uniform structural stable
interval. This includes all actual exits and POSTvalues. The new law
is not identified with the original MRP martingale law.

## 5. Exact born populations, with the same weighted prior

At a physical time t and positive joint copy horizon tau, use the
actual q-law incoming population, equivalently the W-weighted original
population. Let its copied tagged densities be `rho_i`. Define

    P_i=rho_i *_v p_H,

    G_i=(1/f)E_(Q^q)[1_(I=i)int h[q_t](w)
                                      k_tau(o-Z_t-(0,w))dw],

    R_i=E_(Q^q)[1_(I=i)int r[q_t](w)
                                      k_tau(o-Z_t-(0,w))dw].
                                                               (SCS16)

The incoming rows in these expressions retain their genuine history.
Under the tilted law the original source flag has rate `(1+omega)f`.
Further thinning those flagged events by `1/(1+omega)` realizes the
rate-f channel h[q] whose true birth is G. The same flag is not assigned
the old rate under both laws.
They satisfy exactly

    G_i=P_i-R_i/f,
    (1-delta)P_i<=G_i<=(1+delta)P_i.                (SCS17)

Both G and P preserve the same tag masses as rho. G is the normalized
TRUE source birth, not a separately chosen smoothing of an unrelated
ordinary population.

The source's relative mark derivatives in SCS10, or independently the
copy's derivatives, give G_i vertical scores at scale

    max(H,tau^(1/sigma)).                           (SCS18)

Therefore CBR's actual latent-coefficient argument applies to the
instantaneous born population G, with its full receiving law:

    C_born(G,tau)/r_G <=C/(H^sigma+tau).             (SCS19)

The attached actual even future multiplier may still retain tag and
history. Integrating the right side from zero to `H_c` costs
`C log(1+H_c/H^sigma)`. This is a BIRTH estimate. No descendant score
propagation has been inferred.

## 6. Exact cancellation with the smoothed tensor current

Let `b=rho_1/rho`, `r=pi_1-int rho b^2`, and define the positive
additive-noise Dirichlet term

    D_P=E_(rho,I)int p_H(w)[b(O+(0,w))-b(O)]^2dw.
                                                               (SCS20)

Its identity is `Err_P(b)=r+D_P`; it follows by conditioning I at the
incoming observation O. Let

    T_sm=int[2b R_1-b^2(R_0+R_1)].                  (SCS21)

This is the physical current of the smoothed core tensor in SCS6,
tested against the ACTUAL posterior b. It includes no independent-copy
subtraction of its own. Equivalently,

    T_sm=2int(J_(R,1)*p_H-b J_R*p_H):D_v^2 b
               -2int(J_R*p_H):(D_v b tensor D_v b),

with the same joint copy already applied to all tensor measures.
At every positive copy floor this identity follows with cutoffs and
then their legitimate limits; the finite signed-measure expression
SCS21 also defines it directly.

The zero tagged masses of R_i imply

    T_sm=-sum_i int R_i(i-b)^2
         =f[Err_G(b)-Err_P(b)].                    (SCS22)

The genuine source in the weighted original-row convention has
information contribution

    S_h=omega f[Err_rho(b)-Err_G(b)]
       =-omega f D_P-omega T_sm.                   (SCS23)

If T_k denotes the residual information current of the weighted
original row and T_q that of the complete tilted row, both with the
same independent copy subtracted, then

    D E(rho)=T_k+S_h=T_q,
    T_q+omega T_sm=T_k-omega f D_P.                 (SCS24)

This is the exact signed cancellation. The source already belongs to
the complete q row. Adding S_h again to T_q would be incorrect.

The signed smooth kernel also gives the explicit estimate

    |T_sm|<=kappa_sm Err_P(b)
            =kappa_sm(r+D_P),

    S_h<=omega kappa_sm r
                   -omega(f-kappa_sm)D_P.          (SCS25)

Thus the positive normalized source clock is kappa_sm, which is
smaller than its actual birth rate f by the factor in SCS8. This
estimate concerns the true receiving error and its same-population
Dirichlet term; no large-shift likelihood ratio for the joint copy is
used.

## 7. The true receiving refit is paid at the full source rate

Let `beta_G=G_1/G`, `r_G=Err_G(beta_G)`, and

    R_G=int G(b-beta_G)^2.

This is precisely the refit from the ACTUAL posterior b to the smooth
born posterior, on its TRUE full-tail receiving population. The exact
square decomposition gives

    Err_G(b)=r_G+R_G.                               (SCS26)

Write `r_P=Risk(P)`. Common additive convolution is a Markov channel,
so `r_P>=r`. The function `x y/(x+y)` is increasing in each colored
mass and homogeneous, so SCS17 gives

    r_G>=(1-delta)r_P.

Combining this with the exact source formula yields the coercive
comparison

    S_h<=omega kappa_sm r
           -omega(f-kappa_sm)(r_P-r)
           -omega f R_G.                           (SCS27)

In particular, a source estimate that keeps only separate native
decoder errors would miss the last negative square. It is now paid
on the same weighted population's true birth law, without division by
an old ordinary-population floor.

Along actual diagonals `t=L-tau`, fixed tag masses and SCS24 imply

    d_tau log(r+eta)=(T_k+S_h)/(r+eta).

Hence on a positive-copy diagonal interval,

    int T_k/(r+eta)d tau
       >=log[(r_coarse+eta)/(r_fine+eta)]
           -omega kappa_sm(H_c-tau_0)
           +omega(f-kappa_sm)int (r_P-r)/(r+eta)d tau
           +omega f int R_G/(r+eta)d tau.           (SCS28)

All endpoints are the actual different physical times. This is a
paid relative source comparison, not yet a current upper bound.

## 8. Faces, full tails, and the remaining obstruction

The positive source changes velocity and preserves position, so its
spatial source projection vanishes. The complete signed spatial
current comparison with the original law has the same full four-face
functional as MAS26, with the actual variation bound from SCS15 on
the chosen finite horizon. Its exponential factor is not hidden. If
one instead works entirely on the complete q law, its initial tag
law, uniform stable bounds, and direct TSC budgets supply its own
coarse/fine phase faces as in MAS; no closeness to the old law is
required for that separate pressure argument.

The source h has a full stable tail. Consequently q need not agree
with k outside the original core radius R. All of those added jumps
belong to the complete row in SCS24. The original full complementary
large-jump action also remains present. This construction does not
replace it by a cutoff or a favorable sign.

SCS24 controls an EXACT smoothed tensor current and SCS27 pays its
receiving refit. Neither identity estimates

    div_v div_v[J_R[q]-J_R[q]*_v p_H]

in the normalized copied balance, nor deletes the complementary tail.
When H is much broader than R, that unsmoothed difference need not be
small at a copy scale comparable to R. The opposite fine-mollifier
limit has its own source/rate cost and has not been substituted here.

The next executable step is to compare the remaining original current
T_k with the smooth born current while retaining the original negative
jump square and the newly paid full-tail receiving refit R_G. The
birth-only estimate SCS19 and the exact coercivity SCS27 identify the
terms available for such a comparison. That comparison is still
unproved, and no resolution of the unrestricted target is claimed.

Internal frozen inputs: JSF `e0188708ab2e323db9494e2faa0de5e1eea961cf`;
SSR `8f47f6ada11c42eeccc6981fd85bf13532666ea2`;
SLC `6f839e31065f19a7f1d23f904088410ed41dde6e`;
CBR `5dd3b3572b229db29b7b87e036d95964a0d24507`;
MAS `52b04ca379551a62d9a52c362027edb4f80258ac`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
