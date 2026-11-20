# Full-row information splitting: exact receiver debit and spatial cancellation

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete identities and scale calculation; NOT a favorable bound on
the EWR current and NOT a resolution of the target.

This note keeps the large jumps of the ORIGINAL law instead of replacing
them by a suppression likelihood. It records precisely what that buys and
what is still unpaid. The identities below need no density of the physical
law, no source-receiver symmetry, and no ordinary/receiver trace
identification. The observation density is supplied only by an independent
positive smooth convolution kernel.

Relevant prior results: EWR, `../2026-11-02-evening/root_exponential_rectangle_current_reduction.md`,
blob `eef042befe06f2fde5a5e206bba7b154bb39a08b`; SFT,
`../2026-11-02-evening/copy_spatial_flux_refitting_and_true_faces.md`,
blob `7d7a4973148fe61a89157ea6101c4cb293aac211`; PST,
`../2026-11-02-evening/copy_original_profile_spatial_trace_poisson.md`,
blob `3bbea01809952f61915f6758eaa86d7ff5164f93`; CGL,
`alternative_coarse_gaussian_density_lindeberg.md`, blob
`30ccb3719267ffb6905b01a80228fee0fa2039a1`; and EGR,
`root_even_jump_gaussian_information_remainder.md`, blob
`4db0612314b36aa0beba4dd8837a298f26f0f699`.

## FIS1. Finite original jump channels and the exact binary perspective term

Fix a physical time at which the relevant compensators are defined. Write
`Z=(X,V)` for the actual phase point and `I in {0,1}` for its immutable
initial tag. Let `G` be an independent joint phase noise with positive smooth
density `g`, let `O=Z+G`, and define

    p(y)=E g(y-Z), q(y)=E[I g(y-Z)], b(y)=q(y)/p(y).

Let `A` be a symmetric measurable set of increments separated from zero.
The actual even row is `K(Z,w)`, with

    lambda |w|^(-d-sigma) <= K(Z,w) <= Lambda |w|^(-d-sigma).

The argument also applies to any finite increment channel, without
evenness. Put `u_w=(0,w)` in PHYSICAL coordinates. The uncolored and colored
observed jump sources are exactly

    F_0(y)=E integral_A K(Z,w)[g(y-Z-u_w)-g(y-Z)]dw,
    F_I(y)=E integral_A I K(Z,w)[g(y-Z-u_w)-g(y-Z)]dw.

Their contribution to the derivative of `E_Z=int q^2/p` is

    T_A = integral [2b F_I-b^2 F_0]
        = E integral_A K(Z,w)
             [(I-b(O))^2-(I-b(O+u_w))^2]dw.          (FIS1.1)

To verify it, change variables by `u_w` in each gain term and use
`2Ib-b^2=I^2-(I-b)^2`. All integrals are absolutely convergent because
`0<=I,b<=1` and the channel has finite intensity. No refitted posterior is
inserted: BOTH evaluations use the same function `b` of the original
ordinary observed law. The second square is evaluated on the genuine
receiver measure of the actual channel.

For `A={|w|>r}`, let

    q_r=Lambda |S^(d-1)| r^(-sigma)/sigma,
    r_Z=E[(I-b(O))^2].

Then FIS1.1 gives the one-sided estimate retaining an explicit debit,

    T_(>r) <= q_r r_Z
        - E integral_(|w|>r) K(Z,w)(I-b(O+u_w))^2 dw. (FIS1.2)

In particular `T_(>r)<=q_r r_Z`. This is sharper than bounding the two
finite-channel terms separately by their total masses, but it is not a
sign theorem.

## FIS2. A true original-profile comparison, with its exact source cost

Let `U(Z)` be any bounded Borel original profile, chosen on the genuine
jump source and receiver traces when these differ from an arbitrary
ordinary representative. Set

    e=E|I-U(Z)|^2,
    G_A=E integral_A K(Z,w)|U(Z+u_w)-U(Z)|^2 dw,
    R_A=E integral_A K(Z,w)|U(Z+u_w)-b(O+u_w)|^2 dw.

If the channel rate is at most `q_A`, then

    E integral_A K(Z,w)|I-U(Z+u_w)|^2 dw
                                      <=2q_A e+2G_A. (FIS2.1)

For every `0<eta<1`, the elementary inequality
`|a+c|^2>=(1-eta)|a|^2-(eta^(-1)-1)|c|^2` therefore yields

    T_A <= q_A r_Z -(1-eta)R_A
                         +2 eta^(-1)(q_A e+G_A).     (FIS2.2)

Thus true postvalue energy supplies a paid comparison with an explicitly
retained receiver/readout mismatch. It does not by itself bound that
mismatch by an ordinary-law error or prove its coercivity against the
spatial covariance current. In particular, replacing `R_A` by an integral
under the original ordinary phase law is not licensed by this calculation.

For a sharp martingale profile, the genuine `G_A` is part of its original
quadratic jump energy. Its appearance here does not pay the factor `q_A`
in front of the ordinary fidelity error. Any later use must integrate the
actual time-dependent versions of these quantities before asserting a
small error.

## FIS3. Velocity jumps contribute exactly zero to spatial information

Let `O_X=X+G_X` be the spatial coordinate of the SAME joint observation.
Integrating either `F_0` or `F_I` in the observed velocity variable gives
zero, because `u_w` has zero spatial component. Therefore the direct
contribution of every finite velocity-jump channel to

    E_X=integral q_X^2/p_X

is exactly zero. Equivalently, the spatial posterior `b_X(O_X)` is unchanged
when `O` is replaced by `O+u_w`, so its version of FIS1.1 vanishes event by
event. This holds for correlated joint copy noise as well as product noise.

Consequently the finite-channel term FIS1.1 contributes entirely to the
conditional information `J=E_Z-E_X`. Conditional-mean optimality gives
`r_Z<=r_X`, where `r_X=E[(I-b_X(O_X))^2]`, and hence

    T_(>r) <= q_r r_X.                               (FIS3.1)

This is a cancellation of the DIRECT velocity-collision contribution.
It does not remove transport of `X`, the variation of the observation
horizon, or the four actual faces of `J` in a directed copy rectangle.
With the compatible reflected stable copy, EWR has already collected
those terms into the remaining original-law current

    W_w = signed spatial-cutoff limit of
          integral 2w p_X grad b_X dot
                    Cov(I,V+c_h X | O_X),
    c_h=(sigma+1)/(sigma h).

The present identity is consistent with, and does not improve by itself,
`W_w=B_w(E_X)` or EWR's necessary strictly positive lower bound along a
sharp failure family. It locates a possible additional estimate at the
genuine receiver debit in FIS1.1/FIS2.2, not at a nonexistent direct
spatial jump source.

## FIS4. Exact density-power tail identity and its contrast factor

For comparison with CGL, let the base Levy measure be
`nu(dw)=|w|^(-d-sigma)dw` and write `K=k nu`, `lambda<=k<=Lambda`.
At fixed `w`, the observed conditional coefficient

    a_w(y)=E[k(Z,w)|O=y]

lies in `[lambda,Lambda]`. The finite-tail source can be written

    F_0(y)=integral_A[a_w(y-u_w)p(y-u_w)-a_w(y)p(y)]nu(dw).

For an exponent `p0>1` (distinguished from the density `p`), its exact
contribution to `int p^p0` is

    T_A^(p0)=p0 integral_A integral a_w(y)p(y)
                    [p(y+u_w)^(p0-1)-p(y)^(p0-1)]dy nu(dw).

Young's nonnegative remainder

    D_(p0)(b,a)=b^p0+(p0-1)a^p0-p0 a^(p0-1)b >=0

gives the exact decomposition

    T_A^(p0)
      =(p0-1) integral_A integral
          [a_w(y-u_w)-a_w(y)]p(y)^p0 dy nu(dw)
       -integral_A integral
          a_w(y)D_(p0)(p(y),p(y+u_w))dy nu(dw).       (FIS4.1)

In particular,

    T_A^(p0) <= (p0-1)(Lambda-lambda) nu(A) int p^p0. (FIS4.2)

The factor `p0-1` is real and must be retained. The negative Young remainder
is also real; dropping it is only a one-sided estimate. Neither the
coefficient-difference term nor that remainder has a sign that makes their
sum nonpositive for arbitrary measurable rows.

## FIS5. What the natural scale-dependent Gaussian split actually costs

This section is a scale calculation, not a CGL extension to the full row.
Work in free coordinates with `L_r=(-r I,I)^T`. Let

    beta=2/sigma-1>0,
    C_(s,t)=integral_s^t (t-r)^beta L_r L_r^T dr,
    h=t-s.

Then `partial_s C_(s,t)=-h^beta L_s L_s^T`. In coordinates sheared at `s`,
the covariance matrix is

    C_h = [[2 h^(beta+3)/((beta+1)(beta+2)(beta+3)),
                         -h^(beta+2)/((beta+1)(beta+2))],
           [-h^(beta+2)/((beta+1)(beta+2)), h^(beta+1)/(beta+1)]] tensor I.

Direct inversion gives

    L_s^T C_(s,t)^(-1)L_s=2(beta+2)h^(-2/sigma) I.   (FIS5.1)

Choose a small fixed `delta>0` and split the ORIGINAL row at
`r(h)=delta h^(1/sigma)`. The small-jump covariance is

    integral_(|w|<=r) ww^T K/2
         =delta^(2-sigma)h^beta A_r,
    A_r=r^(sigma-2) integral_(|w|<=r) ww^T K/2,

where `A_r` has structural ellipticity bounds. Use observation covariance
`2a delta^(2-sigma) C_(s,t)` with `a` in a fixed positive compact interval.
For every retained jump, its squared Gaussian precision is bounded by
`C delta^sigma`. The normalized fourth-order remainder calculation of EGR
therefore has order

    small-jump Taylor error <= C delta^sigma/h.       (FIS5.2)

This follows equally by multiplying the fourth jump moment
`C r(h)^(4-sigma)` by the square of the Gaussian precision
`C delta^(-2(2-sigma)) h^(-4/sigma)`.

Meanwhile the actual discarded-from-Taylor but NOT discarded-from-law tail
has rate `C delta^(-sigma)/h`. Its binary positive term is bounded by

    C delta^(-sigma) r_Z(t,h)/h,                     (FIS5.3)

and FIS4.2 gives a density-power positive term
`C(p0-1)delta^(-sigma) int p^p0/h`.

For fixed `delta`, neither FIS5.2 nor the last density-power estimate is
integrable down to `h=0` if used separately. PST's available spatial-risk
bound has a logarithmic decay of order `1/sqrt(log(1/h))`, which likewise
does not make the upper estimate FIS5.3 integrable against `dh/h`.

There is a SECOND distinct obligation before invoking CGL's finite-matrix
amplitude telescope: `A_(r(h))` is itself a changing feature as `h` varies.
CGL compares posterior fluctuations of the SAME coefficient matrix under
different Gaussian observation amplitudes. A telescoping argument that
silently holds `A_(r(h))` fixed between different horizons omits a radial
feature variation term. Arbitrary bounded measurable radial dependence
provides no stated control of that term. The saved dyadic-feature
obstructions already warn against replacing it by an unsigned universal
feature budget. An actual dynamic cancellation with the Young or genuine
receiver debit is a possible new obligation, not a proved consequence of
this split.

## FIS6. Precise continuation point

Keeping the full row avoids any exponential suppression likelihood. It
also preserves the exact original profile, endpoint fidelity, and true
postvalue energy. What remains is a favorable combined estimate using the
genuine receiver debit and the spatial transport/refitting term, with all
copy faces retained. A bound on full-phase density is unavailable in this
generality: the independently checked common-start IM extension in
`alternative_common_start_phase_density_obstruction.md` supplies actual
full-row counterexamples to that auxiliary density claim. It makes no
corresponding assertion about the spatial marginal or the target Holder
estimate.

No part of FIS1--6 supplies the missing EWR upper bound.
