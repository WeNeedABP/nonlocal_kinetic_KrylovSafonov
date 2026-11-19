# Fractional selector regularization, low-height row moduli and a square-action range

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **FSR32**, version 1.
Status: written auxiliary estimates and a restricted-law comparison;
independent audit requested. The native communication/retention comparison
is not closed.

## 1. Inputs, provenance and what is being changed

Use the nonnegative compatible union envelope of UGL32 v1, blob
`5c721217102b734b832735f360707121a55f0c78`, with its actual law and honest
source-region stop, and the original native instantiation NUI32 v1, blob
`ea75929d1a40cd28b12e28595d65b107980216c2`. The new parameter below is the
mark profile in the smooth sign selector. All original fields, contacts,
paired curvatures, physical transport and full receiving tails stay the
same. The UGL/NUI sources have separate independent reviews at these
frozen versions.

Unbounded native envelope laws are not first established here: JSE,
`research/2026-11-04-window/core_joint_stable_envelope_actual_law.md`,
blob `e63712914b06e38720522aef1134762d1bae7f0c`, already constructs actual
joint stable envelope laws with full native work and receivers. Likewise
the upper constant inner-core replacement and its quadratic-metric cost
are in OEG,
`research/2026-11-04-window/regularization_upper_core_ordered_envelopes.md`,
blob `071c35ad2341df54ff0f8a12f5eabbf892149953`, and JSE section 6. Their
logarithmic metric gap does not by itself beat a small common component.
The present estimates use one exact state-only union selector and inspect
its own regularity on low envelope heights.

Let `0<sigma<2`, fix the metric parameters delta,b>0, and put

    Q_t(z-z')=|x-y-(t-T_*)(c-v)|^2/(2delta)+b|c-v|^2,
    S=sup_t |t-T_*|,
    A_Q=b+S^2/(2delta),       m=(Lambda+lambda)/2.

For `sigma<kappa<2` replace the former `min(|w|^2,1)` by

    r_kappa(w)=min(|w|^kappa,1),
    q_U=m-(Lambda/2) a_w/sqrt(a_w^2+epsilon^2 r_kappa(w)^2),
    a_w=delta_w^2 U,         epsilon>0.                 (FSR1)

The row still lies in `[lambda/2,Lambda+lambda/2]` and is increment-even.

## 2. The exact source law survives this replacement

The scalar margin proof in RAP31/UGL32 uses the regularizer only through
the elementary approximation of an absolute value by
`a^2/sqrt(a^2+s^2)`, whose error is at most s. Substitute
`s=epsilon r_kappa(w)` in that proof. The sole new additive source is

    C_epsilon,kappa
      =(Lambda epsilon/4) int r_kappa(w) nu(dw)
      =(Lambda epsilon |S^(d-1)|/4)
                    [1/(kappa-sigma)+1/sigma].         (FSR2)

This is finite precisely because kappa>sigma. Every margin on the full
original contact curvature and full envelope curvature remains the same.
At each fixed classical stage, q_U is continuous in the sender for every
nonzero mark. On smooth compact tests its full generator is continuous,
by the uniform bounded row and the usual small-mark quadratic domination.
The finite-annulus construction, compact-contact source passage, stable
beta-moment uniform integrability and honest-exit optional sampling in
UGL32 therefore apply verbatim, replacing its C_epsilon by (FSR2).
In particular the native normalized budget is

    B=E U_0+(h_j/alpha+C_epsilon,kappa)T.                (FSR3)

One may hold epsilon, kappa and the metric fixed before j and alpha are
sent through the native limits. This gives a finite additional normalized
source. It does not make that source tend to zero.

## 3. Square-root Lipschitz and semiconcavity estimates

For every one of the fixed nonnegative competitor heights h_i(t,y,v),
the function

    z -> sqrt(h_i(t,y,v)+Q_t(z-(y,v)))

is 1-Lipschitz in the norm `||.||_Qt=sqrt(Q_t(.))`. This is the reverse
triangle inequality in the augmented Euclidean vector consisting of the
metric coordinates and the fixed coordinate sqrt(h_i). Taking the infimum
over all competitors preserves that Lipschitz estimate. Thus globally
at the same time,

    |sqrt(U(t,z'))-sqrt(U(t,z))|<=||z'-z||_Qt.           (FSR4)

Every competitor has the same quadratic Hessian in the center variables.
Subtracting Q_t(z) makes each competitor affine in z plus a constant.
Its infimum is concave, so U is globally semiconcave and

    delta_w^2 U(t,x,c)<=2 A_Q |w|^2.                   (FSR5)

No Hessian or spatial modulus of the original fields enters these two
inequalities. In particular, if U(t,z)<=H and |w|<=1, (FSR4) gives

    |a_w(t,z)|<=4 sqrt(H A_Q)|w|+2 A_Q|w|^2
              <=L_H |w|,
    L_H=4 sqrt(H A_Q)+2 A_Q.                          (FSR6)

The two-sided bound (FSR6), unlike (FSR5), uses the low-height condition.
For a pure position displacement xi, put
`d_xi=|xi|/sqrt(2delta)`. Applying (FSR4) to the three terms in a_w,
and then to their displaced versions, shows that for U(t,z)<=H,
|w|<=1 and |xi|<=1,

    |a_w(t,x+xi,c)-a_w(t,x,c)|
                    <=C_(H,delta,b,S)|xi|.             (FSR7)

For example each received square root is at most
`sqrt H+sqrt(A_Q)|w|`, and changing its center by xi changes its square
by at most `2(sqrt H+sqrt(A_Q)|w|)d_xi+d_xi^2`. Sum the two received
terms and twice the central term. This yields (FSR7) with an explicit
finite constant uniform in the native exponent and classical index.

The derivative of `a/sqrt(a^2+s^2)` has absolute value at most 1/s.
Consequently, on those sender/mark ranges,

    |q_U(t,x+xi,c,w)-q_U(t,x,c,w)|
       <=C min(1, C_(H,Q)|xi|/(epsilon |w|^kappa)).       (FSR8)

## 4. An all-order weighted spatial modulus in kinetic units

Choose additionally `kappa<1+sigma`, possible for every 0<sigma<2.
At physical velocity scale r, compare senders whose position separation
is `r^(1+sigma) xi`, |xi|<=1. In normalized marks w=r eta, (FSR8) gives
the parameter `A=C_(H,Q) r^(1+sigma-kappa)/epsilon`. For 0<A<=1,

    int min(1,|eta|^2) min(1,A |eta|^(-kappa)) nu(deta)
       <=C Phi(A),

    Phi(A)=A                         if kappa+sigma<2,
           A(1+|log A|)              if kappa+sigma=2,
           A^((2-sigma)/kappa)       if kappa+sigma>2.  (FSR9)

To check this, split the radial integral at A^(1/kappa) and 1. Below
the first point integrate rho^(1-sigma). Between the two points integrate
`A rho^(1-sigma-kappa)`. Above one the integral is bounded by C A.
The marks |r eta|>1, where (FSR8) was not invoked, contribute at most
`C r^sigma` by the bounded row. Thus the normalized full weighted
operator difference tends to zero uniformly on low-height senders,
with bound `C Phi(A)+C r^sigma`. No full-mark row supremum or unweighted
square-mark bound is implied by this statement.

This modulus is not currently a premise match for the audited DPC29
patch theorem: DPC29 requires an actual accessible patch in a certified
angular/finite-partition class. Nor does (FSR9) alone imply XLP29's full
unweighted Hellinger integral. The exact sources inspected are DPC29
`f683a9744b15f8164230f0c7510cb1a066d3dc14`, audit
`9d16d986c5ceb41c9a82ff42ace0fbad5ca4c169`, and XLP29
`69bbd22b389b6922bc76d7911b48d4b5f9c5d72c`, audit
`8460d85c350ce6538ad9111d57865331262d123d`.

## 5. Finite full square action for sigma<2/3

If sigma<1, one can choose sigma<kappa<1. From (FSR6),

    |q_U-m|<=C min(1,(L_H/epsilon)|w|^(1-kappa))
                        on U<=H, |w|<=1.              (FSR10)

This is uniform approach to a constant inner row on that low-height
region. Squaring and integrating is finite when

    2(1-kappa)>sigma.

Both requirements on kappa can be met if and only if sigma<2/3.
For such a choice, the square-root row difference has the bound

    int |sqrt(q_U)-sqrt(m)|^2 nu(dw)
        <=C [1+(L_H/epsilon)^2/(2-2kappa-sigma)]
        =:G_H<infinity                       on U<=H.   (FSR11)

The outer marks in (FSR11) are retained, using their finite total rate.
The factor comparing differences of square roots to differences of rows
uses only the fixed positive ellipticity interval. A sharper large
L_H/epsilon estimate is available by also using the minimum in (FSR10),
but its growth in the metric still does not close the comparison below.

For a global comparison, fix a continuous cutoff zeta with zeta=1 on
[0,H], zeta=0 on [H+1,infinity), and 0<=zeta<=1, and define

    qbar=m+zeta(U)(q_U-m).                              (FSR12)

The whole full-tail row qbar satisfies (FSR11) with H+1 everywhere,
uniformly in the native exponent and classical stage at fixed metric.
It agrees with q_U before the actual height stop U>=H. It is still
increment-even and in the same ellipticity interval.

Here is a direct law interpretation of that deterministic square-action
bound. Start from the additive stable kinetic law of row m. At a finite
inner cutoff change the exterior predictable rate to qbar by the marked
likelihood. Bounded rate ratios and (FSR11) bound every finite likelihood
moment by `exp(C_l G_(H+1) T)`, uniformly in the cutoff: the logarithmic
moment remainder is a bounded-contrast multiple of
`(sqrt(qbar)-sqrt(m))^2`. The compensated logarithmic likelihoods converge
as the cutoff decreases to zero, since their quadratic variations and
finite-variation compensators are controlled by the same integrable
square action. The limiting likelihood is positive and has mean one.
Its change of measure has full compensator qbar nu. Symmetry cancels
the truncated velocity drift, so physical X'=C is unchanged.

The reverse likelihood has the same bounded square-action property.
Applied to any full qbar martingale law it produces the unique additive
stable kinetic law. Reversing the change of measure proves weak uniqueness
of this globally modified law, as well as equivalence of the two path
laws on each finite horizon. This argument applies from each deterministic
entrance point and at restarts; it gives a canonical Markov continuation.
One can therefore paste this continuation to the UGL source law at the
first true domain or height exit. Up to that stop qbar=q_U; uniqueness
identifies the pasted full law with the same canonical comparison law.
All original source conclusions and the actual exit value survive.

In particular the un-killed full qbar law has phase marginals equivalent
to those of the additive kinetic stable law at every positive physical
time. The latter have positive densities, so different compact entrance
populations have a positive common phase component. Quantitative transfer
via the likelihood moments retains its G_(H+1), metric and time dependence.
No positivity is asserted after killing in disconnected low-height sets.

## 6. Why this is still not native closure

NUI32's fixed-metric argument gives, after the native limits, a retention
error bounded by

    2 B/H + 2 C_gap B/(L-2H),       L>2H,

with metric displacement at most exp(-L). At fixed epsilon, (FSR2) adds
only a finite amount to B, so constant-accuracy retention remains valid.
But the required sharp metric makes A_Q and hence G_(H+1) grow with L.
The likelihood/common-component lower bounds above deteriorate with
that quantity. The available estimates do not establish that their
common mass exceeds the displayed retention error for any parameter
choice. Their failure to establish it is not an impossibility theorem.

For sigma>=2/3 the simple Lipschitz estimate does not give (FSR11) for
any source-integrable power regularizer. Alexandrov differentiability
of a semiconcave envelope at Lebesgue-a.e. point is not a uniform actual
occupation estimate, and cannot be substituted into (FSR11) without
paying the exceptional set and its constants. For all orders (FSR9)
remains a precise additional structural resource; a compatible theorem
or source-sensitive comparison using it is still required.

The next native action is to exploit the actual paired curvature reserve
or a signed source identity in that comparison, instead of replacing it
by a generic coefficient square cost. MEB32 shows why a generic finite
Hilbert coefficient potential alone cannot pay the normalized moving
mark-entry sum.
