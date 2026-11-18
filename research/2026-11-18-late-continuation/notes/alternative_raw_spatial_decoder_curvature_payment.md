# A raw spatial decoder preserves the sharp modulus and uses the native curvature

Date: 18 November 2026 UTC. Author: `/root/alternative`, following the
raw paired-curvature observation communicated by `/root`.
Identifier: **RSD31**, version 2.
Status: complete fixed-stop decoder/current reduction; independent
audit requested. The remaining spatial transport/covariance sign is open.

The raw native field, averaged in one fixed compact receiving velocity
set and clipped only AFTER that average, retains the coefficient-one
sharp spatial modulus. Its bit error is linear in the native absolute
paired curvature. A true fixed velocity stop pays the noncompact
sender tail once, through the actual removal face. On that stopped
experiment the current error either tends to zero directly or spends
only a vanishing fraction of EMB31's native source.

Version 2 adds only Section 3A's exact inherited spacetime modulus and
its near-bit separation consequence. Version 1, hash
`fc8131805ff7dabcd6d338bf02a560eee7029f52`, is preserved under
`versions/alternative_raw_spatial_decoder_curvature_payment_v1.md`.

## 1. Exact inherited input and the one genuine extra stop

Use the unchanged original common CPB/NFC law, immutable bit I, native
field W, and nonnegative strict fold F of EMB31. The exact sources are
NFC31 `56d129073524b79e267918b34ce2af341689fe97`, EMB31 v1
`fccaa59496b2f27bb6c799f25835a34772820041`, and DPR31 v1
`8fffd84eac1e9846ef013debff117f4dd7e8b3d8`. Its observer may be TKH
or FSO31 v3's full stable kernel, `886f185b8dce8a461e410146edb7e2fae466f03c`.
The shared actual row is increment-even with fixed bounds `q_0,q_1`.

The source and fidelity estimates, on the original law, are

    B F<=-c N,   N>=A_W,
    E F_0<=C alpha+o_j(1),
    sup_(t<=H) E|clip_[0,1]W(t,Z_t)-I|<=C alpha+o_j(1),

    A_W(t,z)=integral |delta_w^2 W(t,z)|nu(dw),             (RSD1)

up to the harmless normalization factor in the inherited definition
of `A_W`. In particular optional sampling of the nonnegative strict
fold yields

    E integral_0^(tau wedge H) A_W(t,Z_t)dt
                              <=C alpha+o_j(1)             (RSD2)

for every genuine additional stop `tau` of the original law.

Fix `M` large relative to the original compact entrance, before the
native exponent tends to zero. Stop the actual path at

              tau_M=inf{t>=0:|V_t|>=M} wedge H.            (RSD3)

The original stable maximal estimate, including all inner activity
and all large marks, gives

              P(tau_M<H)<=C_H M^(-sigma).                 (RSD4)

For example, split at a fixed fraction of M, pay the large-mark
intensity, and use the small compensated martingale's quadratic
variation. The fixed initial velocity margin is absorbed by enlarging
M. Before this true stop, `|X_t|<=C_0+HM`; hence all live senders lie
in a fixed phase compact. The original expanding classical boxes still
remain in place until their usual limit. Their source compacts contain
this fixed compact for large j; simultaneous overshoots are removed
only once, at their true receiver.

Let `mu_i^M` be the original tagged measures restricted to `t<tau_M`.
This is a real stopping of the original paths. Its alive generator
is still the original q, and its first exit is accounted for by the
true removal term. No conditioned law is assigned the original row.
All observer priors and posteriors below are recomputed from `mu_i^M`;
they are not silently identified with those of the unstopped experiment.

On every fixed phase/receiver compact the inherited sharp range barrier
gives

                 -C_M alpha<=W<=1+C_M alpha+o_j(1).       (RSD5)

This also follows directly from the two sharp anchors and their fixed
compact spacetime comparison. Apply it on a compact containing the live
senders, the fixed receiving support used next, and the reflected
receivers `2v-c`. Constants may grow with M; M is fixed before alpha.

## 2. The exact raw pairing at a compact sender

Fix a nonnegative smooth compactly supported velocity probability
density `chi(c)`. For a live source `(t,x,v)` write

    d_W=W(t,x,c)+W(t,x,2v-c)-2W(t,x,v)
                        =delta_(c-v)^2 W(t,x,v).

For color zero, both receiving values are bounded below by
`-C_M alpha`; for color one both are bounded above by `1+C_M alpha`.
The displayed identity and the opposite one-sided bounds in (RSD5)
therefore give, for either original bit,

    |W(t,x,c)-I|
       <=|d_W|+2|W(t,x,v)-I|+C_M alpha+o_j(1).          (RSD6)

This is an absolute PAIR-curvature estimate, not a bound derived from
the velocity square bracket alone. The reflected physical receiver is
essential to its linear dependence on the work.

Set

    g_raw(t,x)=integral chi(c)W(t,x,c)dc.

Since `|v|<=M` and `chi` has fixed compact support,
`chi(c)<=C_M |c-v|^(-d-sigma)` off the zero displacement. Integrating
(RSD6) gives

    |g_raw(t,x)-I|
       <=C_M A_W(t,x,v)+2|W(t,x,v)-I|
                                         +C_M alpha+o_j(1). (RSD7)

Let `C_epsilon` be a smooth nondecreasing convolution regularization
of the ordinary clipping map, at radius `epsilon=alpha^2`. It takes
values in `[0,1]`, is 1-Lipschitz, and differs from clipping by at most
`alpha^2`. Define

                     g(t,x)=C_(alpha^2)(g_raw(t,x)).       (RSD8)

Clipping fixes both bits and is nonexpansive. Thus the right side of
(RSD7), with another `alpha^2`, also bounds `|g-I|`. The decoder is
smooth in `(t,x)` at each classical stage, lies in `[0,1]`, and is one
common function for all colors, marks, outputs, and observer horizons.
No uniform bound on its derivatives is asserted.

## 3. The coefficient-one spatial modulus is preserved

At a common physical time and identical receiving velocity, the exact
native same-time sharp estimate is

    |W(t,x,c)-W(t,y,c)|<=|x-y|^(alpha/(1+sigma)).

The admissible classical approximations have the same inherited sharp
constant, or its stated vanishing classical error; the exact sharp
limit has constant one. Integrate with the probability density `chi`,
then use the 1-Lipschitz map in (RSD8). This proves

           |g(t,x)-g(t,y)|<=|x-y|^(alpha/(1+sigma))       (RSD9)

at the exact sharp level, with the same prelimit convention.
There is no fixed multiplicative slope loss. In particular, if two
points have decoder values within `eta` of opposite bits, their spatial
distance is at least `(1-2eta)^((1+sigma)/alpha)` when `eta<1/2`.
For `eta=alpha L` this is an exponential-in-L separation. The estimate
alone does not assert that every live source has such a decoder value.

NVA29 v2 (`87ff2a7f737055a22553488382ec5edd71332432`) was read completely.
It averages a fixed flattened function `psi(W)` BEFORE velocity
integration, uses the square bracket on its own BSH/SBR laws, and
obtains squared color error. The present raw pair estimate uses NFC's
absolute curvature on the unchanged CPB law and clips AFTER averaging.
These distinctions are exactly what preserve (RSD9) and give (RSD7).

## 3A. The inherited spacetime modulus has constant 1+O(alpha)

The complete source is STE,
`research/legacy-root/notes/2026-10-27a/sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
frozen hash `a1de247bcedcfc1a67087f94cacc7252ab3a76b2`, Sections
STE1--5. Its hypotheses are continuity on a whole phase-space time
strip, the coefficient-one same-time sharp modulus, and the viscosity
sandwich `M^- W-H<=T W<=M^+ W+H`, with `H>=0` and the same
extremal normalization. For `0<alpha<=alpha_0<sigma/2`, it proves

    |W(z)-W(z')| <= (1+C alpha) rho(z,z')^alpha
                                      +H|t-s|,

    rho(z,z')^8 = |t-s|^(8/sigma)+|v-w|^8
       +|x-y-(t-s)(v+w)/2|^(8/(1+sigma)).              (RSD9a)

The exact homogeneous ancient profile has H=0. Top-time continuous
traces are included by the one-sided limit. We use that inherited
profile statement; on the admissible classical approximations one
keeps their actual residual/compact approximation error, sends j to
infinity first at every fixed alpha and compact, and only then uses
the exact estimate. No uniform zero residual is assigned to a finite
classical stage.

Set `p=1+sigma` and `R_chi=sup{|c|:chi(c)!=0}`. Apply (RSD9a) at
the SAME receiving velocity c, average in the fixed probability chi,
and then apply the 1-Lipschitz map in (RSD8). This gives the sharper
averaged form

    |g(t,x)-g(s,y)|
      <=(1+C alpha) integral chi(c)
          [|t-s|^(8/sigma)+|x-y-(t-s)c|^(8/p)]^(alpha/8) dc
          +H|t-s|.                                      (RSD9b)

In particular it is at most

    (1+C alpha)
      [|t-s|^(8/sigma)
        +(|x-y|+R_chi|t-s|)^(8/p)]^(alpha/8)+H|t-s|.
                                                          (RSD9c)

The exact Galilean shear is retained in (RSD9b). For the homogeneous
profile and `ell=|t-s|+|x-y|<=1`, since `1/sigma>1/p`, the bracket
to the power 1/8 is at most `C_chi ell^(1/p)`. The fixed factor
`C_chi^alpha` equals `1+O_chi(alpha)` uniformly in the stated range.
Thus

    |g(t,x)-g(s,y)|
                     <=(1+C_(chi,sigma) alpha) ell^(alpha/p).
                                                          (RSD9d)

There is no additive clipping error here: the same 1-Lipschitz
clipping map is applied at both points. This is a near-one spacetime
constant; the coefficient-one claim in (RSD9) remains specific to
identical physical times.

For example, if the two decoder values have deficits e_0,e_1 from
opposite bits, `e_0+e_1<=1/2`, and `ell<1`, then (RSD9d) implies

    log(1/ell)
       <=p/alpha [log(1+C alpha)-log(1-e_0-e_1)]
       <=C p+2p(e_0+e_1)/alpha.                          (RSD9e)

Consequently two `alpha L`-near-bit points are separated in physical
spacetime by at least `c_chi exp(-4pL)`, as long as `2alpha L<=1/2`.
This also follows from STE5's established logarithmic record lemma;
the explicit calculation records that clipping AFTER averaging does
not lose that inherited statement. It supplies neither a uniformly
regular covariance plane nor a joint spacetime occupation density.

## 4. Complete full-mark covariance replacement

Take the same feature `h<=1` and actual observer as in DPR31, with the
new true-stop prior `h mu_i^M`. Let `P,u,Pi_y` be its immutable-bit
observation, and define `X_I` and `X_g` by DPR3--4. The latter has the
usual absolutely convergent paired-product representation because
`g(t,X)` is independent of every output coordinate.

DPR5, (RSD7), the compact raw range, and the original clipped fidelity
give at a positive age r

    |X_I-X_g|
       <=C_M/r sum_i integral h A_W dmu_i^M
                                   +C_M alpha/r+o_j(1)/r. (RSD10)

No physical mark has been discarded. The compact receiver density is
used only to construct the decoder; the covariance still integrates the
entire original mark measure, with q at its actual sender.

By (RSD2), for `r=T-t>=r_f`,

    |integral_0^(T-r_f)(X_I-X_g)dt|
                   <=C_M alpha/r_f+C_M alpha L_f+o_j(1), (RSD11)

where `L_f=1+log(H_0/r_f)` as in DPR31. This tends to zero for
`r_f=alpha^(sigma K)` whenever `0<sigma K<1`. Such a floor is allowed
by all the inherited NPR/EMB/FSO fine-face arguments.

There is a more precise payment on EMB's mass-padded exponential
current. Its native source, recomputed for this same stopped posterior,
satisfies

    S_N=c k sum_i integral h B_i N dmu_i^M,
    k=theta/alpha,   B_i>=A=16,

so (RSD10) implies

    |X_I-X_g|<=epsilon_alpha S_N+C_M alpha/r+o_j(1)/r,
    epsilon_alpha=C_M alpha/(theta r_f).                 (RSD12)

For fixed theta and `sigma K<1`, `epsilon_alpha` tends to zero.
Hence the complete EMB/NPS current retains

    X_g+(1/2)D_q+(1-epsilon_alpha)S_N
                       +(1/2)S_Phi+P_infinity

up to the integrable vanishing remainder `C_M alpha/r` and the same
true removals. The power-reservoir current does not have the uniform
floor `B_i>=16`; for it use (RSD11), not an unsupported absorption.

## 5. The fixed true exit is paid once at the face

The additional true-stop removal secant for EMB's mass-padded risk is
at most `(A+1)` times its actual removed receiving h mass. Since
`h_receiver<=1`, (RSD4) bounds its total by

                       C_H(A+1) M^(-sigma).              (RSD13)

For Brier alone the analogous coefficient is one. Both the continuous
and overshooting exit mechanisms are included. This is a bound on the
actual finite removal, rather than a tail estimate inside a `1/r`
current; it has no factor `log(1/r_f)`.

The coarse entrance is unchanged by this stop, so its observer overlap
and mass-offset lower bound are the original ones. The parent fine
upper bound remains valid for a subpopulation of its true live sources.
Choose M once so that (RSD13), after any declared finite horizon
averaging, is smaller than a fixed fraction of that coarse-to-fine gap.
Then fix this M, choose an admissible K, send the classical stage to
infinity at fixed alpha/floor, and finally send alpha to zero. The
constants `C_M` in (RSD10)--(RSD12) cause no problem in this order.

Consequently a nonnegative limiting signed current with `X_g` in place
of `X_I`, retaining the displayed favorable terms and the small fixed
exit payment, would still give the native contradiction. That signed
estimate is the remaining unproved step.

## 6. Boundary and transport limitations

The ordinary integrated curvature budget does not by itself assert a
small raw decoder error at an arbitrarily prescribed entrance instant.
The coarse and fine faces above remain the IMMUTABLE-bit faces of the
parent functional; no decoder face is substituted. If a subsequent
transport identity needs `g` near the bit at its own initial time, it
must use a separately paid anchor estimate or a deterministic good base
time selected from (RSD2), with the corresponding prior and faces kept.

Likewise, linear color approximation and the coefficient-one spatial
modulus do not bound the absolute material variation
`|(partial_t+V.grad_x)g|` along the actual paths. A future argument may
use a signed weak transport identity, but cannot differentiate (RSD7)
or replace that derivative by its small ordinary integral. These
restrictions preserve the exact remaining native spatial problem.
