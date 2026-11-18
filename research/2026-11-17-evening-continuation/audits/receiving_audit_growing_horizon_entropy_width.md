# Independent audit of HWI28: growing-horizon native and width costs

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Source audited: notes/material_growing_horizon_entropy_width_calibration.md,
HWI28 v1, blob 0f769337b44613c9ec704c55762d41685e8789fb.
Verdict: **NO_GAP_FOUND in the declared CPB/KPF/IWI extension.**
No signed propagation or kinetic-copy slowdown follows from this audit.

## 1. Native horizon dependence

I reread AHB1--3 and CPB6--12 at the cited sources. AHB's two-anchor
range bound is explicitly uniform in the horizon after extracting

    D_alpha(H)=alpha[1+log(2+H)](2+H)^(alpha/sigma).

The actual CPB row has the fixed structural upper bound needed by AHB.
Its selector error is proportional to alpha^2/(1+t)^2, so its time
integral is O(alpha^2) uniformly on all finite horizons. The remaining
CPB terms are H h_j, classical approximation errors and actual
moment/cutoff/overshoot terms. They vanish when j tends to infinity
at the declared fixed alpha,H. Their constants need not be uniform
in H because that limit is taken first.

CPB9 converts the paid absolute curvature to absolute transport with
structural coefficients. Its clipping and squared-compensator estimates
use D_alpha(H)^2, which is bounded by D_alpha(H) in HWI's stated regime.
Thus HWI2 has the displayed limiting horizon dependence. The true exit
and continuation distinction in CPB12 is retained.

No CPB estimate has been imported to SBR's wide auxiliary row, and no
sequence of unrelated finite-terminal fields has been concatenated.

## 2. Decoder, conditional products and entropy width

The same-time sharp modulus does not acquire a horizon factor.
Only the actual native bit-error expectation in the decoder grows.
Markov's inequality therefore gives L_H/z, while layer cake applied
to that same error variable gives integral at most C L_H. The latter
is not obtained by integrating 1/z.

Conditional on one original I, the full copies remain independent.
The majority union bound raises the conditional one-copy error to
q=(k+1)/2. This gives the pointwise min(1,(L_H/z)^q) bound.
For Shannon width, split at a constant times L_H. The coarse part
costs O(L_H); in the tail the substitution z=L_H s gives

    L_H int_1^infinity s^(-q)(1+log s)ds,

which is finite for q>1. Hence the width is O(L_H), not O(L_H^q).
For the different selected-width quantity with weight z^(q-1),
the pointwise sup z e<=C L_H times the genuine layer-cake integral
gives O(L_H^q), exactly as stated.

The original fixed priors and the finite-floor classical limit are
kept. No arbitrary graph or source-weighted product normalization is
introduced.

## 3. Scaled density reference

AHB2 gives velocity beta-moment scale H^(beta/sigma). The deterministic
transport bound gives position scale H^(beta(1+1/sigma)), for H>=1.
The compact initial data, any fixed number of original conditional
copies, and the K_h observation with h<=1 all fit the same scaled
moment bound. A first velocity moment is not required.

The determinant of one kinetic scale matrix is H^Q_d, where
Q_d=d(1+2/sigma); for k blocks it is H^(kQ_d).
For rho_H<=1, normalized relative entropy of the subdensity
f=P 1_(P<=1), of mass m, gives

    int f log(1/f)<=int f log(1/rho_H)-m log m
                   <=int P log(1/rho_H)+1/e.

This reconstructs HWI9 and its O(1+log H) cost. The convolution
density upper bound remains independent of H. It therefore supplies
the same single observation-interval ceiling as IWI.

Combining the low-density entropy bound with the fixed ceiling
reconstructs the repair error
C delta(1+Z+log H)exp(C delta Z). Its width integral retains the
extra Z. No density lower bound or changing ceiling is used.

## 4. Physical-time mass and exponent choices

HWI12 includes the actual physical-time measure mass W_H.
Plain dt contributes H; replacing it by dt/H also rescales the
physical boundary flux and is not free. This is the essential
normalization in the growing-horizon use.

For H=Z^r and alpha Z bounded, alpha log H tends to zero and
L_H=O_r(log(e+Z)). With bounded W_H, the strict inequalities

    b sigma>1, c>1,
    a>1+b(2d+sigma+1)

make all relative approximation errors times that logarithm vanish.
The nearly linear dictionary count and the safe density exponent
follow from IWI with logarithmic margins.

For unnormalized dt, the stated polynomial choices pay H A log Z.
The dictionary then has the larger polynomial cost, and HWI explicitly
requires rechoosing the safe exponent and the fixed majority against
that actual rank. It does not carry over the cheaper normalized
dictionary or a boundary estimate from another time measure.

## 5. Scope

The AHB normalization debit under an actual dilation is retained,
while HWI itself performs no such dilation. A future signed current,
copy-speed change, or physical boundary averaging still needs its
own calculation. This audit establishes only the horizon dependence
of the stated native, fine-decoder, entropy-tail, width and source
interfaces.

Dependencies checked:
AHB 1f03dfed40ed048469ae409ca9921d6bc36be82c;
CPB v2 9c264371414cff9e6206dfe9c9abb6c36147c00d;
KPF28 v1 ce168742b3c4957b4f800b1abd6619c019708412;
IWI28 v1 a85ee7c7903344e3f16ec68e38a42dee0b4c24f0;
SKR28 v2 d6d1362764f835a282ded962c6af64925e17fe31.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
