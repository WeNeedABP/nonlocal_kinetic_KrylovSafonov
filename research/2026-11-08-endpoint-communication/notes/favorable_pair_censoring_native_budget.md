# Censoring positive own-curvature pairs has no exponential native debit

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: FPC.
Status: **auxiliary actual-law construction with cutoff-uniform native
budgets; independent audit requested.** The retained negative-pair
forecast displacement is not bounded here.

The full outer-jump suppression used as a TSF diagnostic has a large
survival-likelihood cost if one merely transfers native expectations.
There is a genuine improvement when only positive own-curvature pairs
are suppressed: the raw TSC drift becomes more favorable, so its
budgets can be proved directly under the new law with no such cost.

## 1. Keep a common source while censoring the favorable pairs

Start with the same actual TSC law Q, immutable tag I, raw field U,
and own deficit

    Y(t,z;I)=I+(1-2I)U(t,z),
    Y_t=Y_0+N_t-A_t,
    dA_t>=c_0 C_U(t,Z_t)dt,
    C_U(t,z)=int |delta_w^2 U(t,z)|nu(dw).                 (FPC1)

Write K_t(w) for its full Lebesgue jump density. Fix H and the common
even source density

    gamma_H(w)=kappa_H p_H(w)<=K_t(w)/2,                  (FPC2)

with p_H as in TSF. For `0<rho<=1`, define the predictable even density

    h_rho(t,w)=[K_t(w)-gamma_H(w)]
          1_(|w|>rho)1_(delta_w^2 Y(t,Z_(t-);I)>0).       (FPC3)

It is a finite channel with total rate at most `C rho^(-sigma)`.
Delete this channel by its genuine survival likelihood, or equivalently
mark it and require that no accepted h_rho event occur, with the usual
compensator exponential. The new actual law Q^rho has row

    K_t^rho=K_t-h_rho.                                   (FPC4)

On each finite horizon this construction is rigorous because the
deleted rate is bounded. The likelihood has expectation one,
conditionally on the initial tag and initial phase, and is bounded
above by `exp(C T rho^(-sigma))`. It can vanish; no strictly positive
likelihood is asserted.

The new row is even, has zero symmetric-truncation velocity drift,
and retains the original stable UPPER bound. It also retains the
genuine source gamma_H at every increment. The uniform stable LOWER
bound is lost in the censored outer directions: those directions have
only gamma_H left. We do not describe Q^rho as another law in the
full original ellipticity class, or insert it into a CBR estimate
requiring a positive stable residual on every mark.

## 2. The direct TSC drift improves

Finite-channel semimartingale change of measure, including the actual
field's continuous martingale part if any, gives

    Y_t=Y_0+N_t^rho-A_t^rho,
    A_t^rho=A_t+(1/2)int_0^t int h_rho(s,w)
                                  delta_w^2 Y(s,Z_s;I)dw ds.
                                                               (FPC5)

The extra compensator is nonnegative. Thus

    A^rho increasing,      dA^rho>=dA>=c_0 C_U dt.         (FPC6)

The identity uses the paired operator normalization. The old
martingale acquires drift `-int h_rho Delta_w Y`, and evenness turns
that integral into the half second difference in FPC5. No derivative
of a shifted field is used. Localization and the original finite raw
curvature clock justify the identity before taking expectations.

The AHB range estimate applies under every existing actual law with
the fixed stable upper bound; it needs no stable lower bound. Hence
the new law has the SAME upper-bound range estimate. Applying AHB's
supermartingale, square-compensator and Tanaka arguments DIRECTLY to
FPC5 proves, on every fixed finite T,

    E^rho A_T^rho<=C D_alpha(T),
    E^rho (A_T^rho)^2<=C[D_alpha(T)+D_alpha(T)^2],
    E^rho int_0^T C_U(t,Z_t)dt<=C D_alpha(T),
    sup_(t<=T)E^rho |F(t,Z_t)-I|
       +E^rho TV(B^F;[0,T])+E^rho [M^F]_T
                                      <=C D_alpha(T),   (FPC7)

where `F=clip_[0,1]U=F_0+M^F+B^F`. In particular the actual full
clipped jump energy is paid. All constants in FPC7 are INDEPENDENT
of rho. The exponential upper bound for the likelihood is NOT used
to transfer these expectations.

The conditional POSTheight versions of these inequalities also hold,
with the same fixed-horizon range envelope and constants. Therefore
TSF's true common-source and age-integrated second-POST estimates
hold for Q^rho with constants depending on H but not on rho.
Their first incoming phase moments stay uniformly tight by the upper
stable estimate. The common free two-source overlap remains positive
uniformly in rho. The same statements include true source exits and
overshoots; none is erased by the censoring construction.

## 3. What remains at an outer background pair

Separate the retained common source gamma_H from the background.
For every retained background mark with `|w|>rho`,

    delta_w^2 Y(t,z;I)<=0,
    Y(t,z+w;I)+Y(t,z-w;I)<=2Y(t,z;I).                    (FPC8)

Let Xi_alpha(t,z) be the raw range envelope, so Y>=-Xi_alpha.
The two individual receiving heights consequently obey

    [Y(t,z+w;I)]_+
          <=2[Y(t,z;I)]_++Xi_alpha(t,z-w),
    [Y(t,z-w;I)]_+
          <=2[Y(t,z;I)]_++Xi_alpha(t,z+w).                (FPC9)

These are genuine same-time receiving statements. In particular the
negative pair cannot send one own height to order one while both the
incoming height and the other receiver's range debit are tiny.
Its ACTUAL jump can nevertheless change velocity by an arbitrarily
large amount. FPC9 does not estimate the later spatial displacement
caused by that changed velocity.

One further quantitative consequence is available. For
`D(t,z;I)=clip_[0,1]Y(t,z;I)`, the elementary bounds
`|D(z+w)-D(z)|<=D(z+w)+D(z)` and FPC9 give a paired bound by a fixed
multiple of the incoming own height and the three range envelopes.
The stable upper row and the fixed-horizon moment estimate imply

    E^rho sum_(retained background jumps,
                         s<=T, |Delta V_s|>rho)
                 |F(s,Z_s)-F(s,Z_(s-))|
                       <=C_T rho^(-sigma)D_alpha(T).     (FPC10)

For this estimate, the receiver range envelopes integrated over
`|w|>rho` cost at most `C rho^(-sigma)` times a fixed enlarged
incoming envelope. At marks below one this is local moderation of
the logarithmic-polynomial range bound; beyond one its sub-sigma
growth is integrable against the stable tail. The constant is uniform
for small alpha and `0<rho<=1`.

Thus the retained outer FIELD jumps have small total variation, for
example when T is fixed and rho=alpha^p with p sigma<1. This is a
field-value statement on actual histories. It is not a small total
variation estimate for their velocity increments or endpoint laws.

## 4. Why the remaining displacement cannot be suppressed for free

Removing a negative own-curvature pair would change the compensator
in FPC5 in the opposite direction. The estimate FPC9 bounds its
receiving own HEIGHT, but it does not restore the lost drift sign.
If one removes all remaining outer pairs as well, the usual bound is
of the form

    new own drift <= C rho^(-sigma)
                        (own height+range envelope),

whose direct Gronwall estimate recovers an exponential factor. The
cutoff-uniform proof of FPC7 therefore cannot be reused after that
second removal.

Nor does FPC10 justify deleting those jumps inside a terminal
free-flight test. Such a deletion changes all subsequent positions,
and the test in TSF is evaluated at that terminal forecast, not at
the live jump point where FPC8--10 apply. The raw field's native
absolute curvature remains vertical and live. Its corresponding
oblique forecast trace is still the exact unpaid quantity.

The useful new fact is that positive-pair censoring leaves one with
only low-height outer background pairs while preserving the entire
native ledger uniformly in the cutoff and preserving a true common
source. A successful next step would exploit FPC8--10 to pay their
SIGNED forecast effect, without applying a second all-pair survival
bound. Such an estimate has not been proved here.

Frozen inputs: AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
TSC `1e1aabb824239c92006303a1ae982093520012d7`;
TSF `df02722e5b0d204c4f8293b20a1d6e918068852d`;
RLE `d865219d53068abac403b414c2510386ef7220f9`;
MRP `24bf43568433987c8b6f000bae1ca60d227d8b25`.
