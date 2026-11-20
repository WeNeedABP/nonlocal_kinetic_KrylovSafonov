# Fractional forecast penalties and bounded native capping

Date: 19 November 2026 UTC. Authors: `/root` (fractional-penalty proposal)
and `/root/kinetic_mollification` (derivation and native-source check).
Status: auxiliary regularisation lemma; independent audit requested.
No unrestricted Hölder theorem or same-history source closure is asserted.

This extends the quadratic forecast envelope in
`mollification_source_scaling_and_forecast_fibers.md` (initial version
`fa33cc04bfae711bde28511881d01f030fd457e0`; its later clarification
specifies Alexandrov points for the unsmoothed operator). The new penalty removes
the quadratic certificate's order restriction. It does not remove
the original normalized native barrier source.

## 1. A uniform central-difference inequality for every fractional power

For Euclidean z,w and every `0<p<=2`,

    |z+w|^p+|z-w|^p-2|z|^p <= 2|w|^p.               (P1)

Proof: concavity of `r -> r^(p/2)` and the parallelogram identity give

    (|z+w|^p+|z-w|^p)/2
      <= [(|z+w|^2+|z-w|^2)/2]^(p/2)
      = (|z|^2+|w|^2)^(p/2)
      <= |z|^p+|w|^p.

This proves (P1), including `p<1`. No derivative or convexity of the
penalty is required. The Euclidean norm is retained.

## 2. Full-mark source inequality

Fix `0<sigma<2`, choose `sigma<p<2`, and let
`nu(dw)=|w|^(-d-sigma)dw`. Suppose g is a classical original field,
globally `0<=g<=1`, with the pointwise source inequality

    (T+L_k)g<=s,       s>=0,
    lambda<=k(t,x,v,w)=k(t,x,v,-w)<=Lambda,            (P2)
    L_k g=(1/2) integral k delta_w^2g nu(dw).

For local sources, all selected contacts must belong to the original
valid source region. No equation is required at far receiving points,
but their actual prescribed values of g are used and are in [0,1].

Let `c(t)=T_*-t`, fix `delta,b>0`, and fix a deterministic velocity v0.
Define

    U(t,y)=inf_(a,v) {
      g(t,a-c(t)v,v)+|y-a|^2/(2delta)+b|v-v0|^p }.     (P3)

Coercivity and continuity give attained contacts. Also `0<=U<=1`.
On compact (t,y) sets, all contacts stay compact, with no need for a
smooth penalty in v. In the classical stage this gives local time
Lipschitz continuity. The y-dependence remains a quadratic inf-envelope,
so

    delta_e^2 U<=|e|^2/delta,
    |sqrt(U(t,y+e))-sqrt(U(t,y))|
                                    <=|e|/sqrt(2delta). (P4)

The second inequality follows by testing the same contact and the
triangle inequality after regarding `g+b|v-v0|^p` as a fixed
nonnegative scalar at that contact. Infimizing and reversing y,y+e
gives the two-sided result.

At a time differentiability point of U and any active contact
`(a*,v*)`, write `x*=a*-c(t)v*`. The envelope comparison gives

    partial_t U(t,y)=Tg(t,x*,v*).                    (P5)

At the output y+c(t)w, use the competitor `(a*+c(t)w,v*+w)`, and use
the opposite competitor at y-c(t)w. Both correspond to the SAME
original x*. The y-penalty is unchanged and (P1) yields

    delta_(c(t)w)^2 U(t,y)-delta_w^2g(t,x*,v*)
                                      <=2b|w|^p.    (P6)

Since `U<=1`, g is nonnegative, and the contact penalty is nonnegative,
the same excess is at most 2. Therefore it is at most

                         2 min(b|w|^p,1).           (P7)

Let `P^-_c` be the forecast extremal operator, still integrated in
the ORIGINAL physical marks w:

    P^-_c U=(1/2) integral {
       lambda(delta_(cw)^2U)_+-Lambda(delta_(cw)^2U)_-}nu(dw).

Its minimizing property, (P2), (P5), and (P7) imply

    partial_t U+P^-_c U
      <=s+C_(d,sigma,p) Lambda b^(sigma/p),           (P8)
    C_(d,sigma,p)=|S^(d-1)|[1/(p-sigma)+1/sigma].

The radial integral is exact:

    integral min(b|w|^p,1)nu(dw)
      =|S^(d-1)| b^(sigma/p)[1/(p-sigma)+1/sigma].

All marks, including the entire exterior tail, appear. Keeping only
`2b|w|^p` on the large tail would be incorrect because p>sigma.
The source depends on the actual original row at a selected contact;
the output selected extremal row depends only on (t,y,w).

## 3. Legal smoothing at nonsmooth envelope points

The envelope may have corners. The preceding contact calculation is
used at points of time differentiability and Alexandrov twice
differentiability in y. This is a full spacetime measure set by the
local time Lipschitz bound, spatial semiconcavity, and Fubini; the
pointwise small-mark integral is finite at those points. The a.e.
inequality is then used in the distributional convolution. On a
compact y set its gradient is locally BV and its distributional
Hessian is a locally finite matrix measure, by semiconcavity. Thus
`||delta_e^2 U||_(L1(K))<=C_K|e|^2` for sufficiently small e. Boundedness
of U supplies the full large-mark integral. Hence `P^-_cU` is locally
L1 in y, including at fixed times where the pointwise operator could
be infinite at exceptional corners. Local time Lipschitz continuity
supplies the corresponding weak time derivative.

Let rho_eta be a smooth nonnegative probability mollifier in y,
supported where `|e|/sqrt(2delta)<=eta`, and set `U_eta=U*rho_eta`.
At each time both `partial_t` and `delta_(c(t)w)^2` commute with this
averaging. The SCM32 Jensen proof applies with

    A_Q(t)=c(t)^2/(2delta),
    beta=min(sigma,1-sigma/2),
    theta=(2-sigma-beta)/2.

It gives, writing `r_ext=(Lambda-lambda)/2`,

    partial_t U_eta+P^-_c U_eta
      <=s+C_(d,sigma,p)Lambda b^(sigma/p)
         +C_(d,sigma)r_ext A_Q(t)^(sigma/2)
                          eta^beta(U_eta+eta^2)^theta. (P9)

The fractional penalty in hidden v has not changed the output
semiconcavity, the square-root estimate, or this Jensen bound.

At almost every t the smoothed inequality holds at every y in the
buffered valid-source region: all spatial terms are continuous after
convolution and their a.e. inequality extends by continuity. A null
set of physical times has zero dt occupation under every actual law.
This makes the smoothed inequality usable as a source certificate,
not merely a small Lp residual requiring an unknown occupation bound.

For `sigma<kappa<2`, a smoothed-sign selector with denominator
`sqrt[(delta_(cw)^2U_eta)^2+epsilon^2 min(|w|^kappa,1)^2]`
adds at most

    C_epsilon=(r_ext epsilon/2) integral min(|w|^kappa,1)nu(dw).

It is increment even, bounded between lambda and Lambda, smooth in
y for each nonzero mark, and depends only on (t,y,w). For c=0 the
paired difference is zero and any fixed admissible row may be used.

## 4. Actual law and parameter order

For a legitimate actual forecast law with this selector, let Y be
the physical forecast process `X+c(t)V`. The material derivative of
`U_eta(t,Y)` is `partial_t U_eta`, and its jump at an original velocity
mark w is the literal shift `c(t)w`. Stopped Dynkin therefore gives
the source comparison of the preceding note with

    A=s+C_(d,sigma,p)Lambda b^(sigma/p)+C_epsilon.       (P10)

The assumption here is an ACTUAL selected-row law and a source-valid
stop. One route is the repository's finite-annulus construction with
the full constant elliptic baseline and accepted finite proposals,
followed by its full-law limit at the fixed smooth stage. Inner-mark
replacement in the generator of U_eta has error bounded by its fixed
local y-Hessian times `rho^(2-sigma)`. The full tail is bounded because
U_eta is bounded. None of these fixed-stage passage constants is a
uniform classical derivative estimate. The same forecast row must
continue after source stops if NDF/RWO communication is invoked.

One must not make a flag-dependent cutoff part of a purported
conservative forecast family. If contacts are only source-valid in
a local region, construct the conservative row first and stop its
source ledger at the honest exit from that region; retain the actual
exit value. This note proves the source identity under these declared
conditions, not uniqueness of every rough Borel martingale problem.

At a genuine zero anchor `(x_i,v_i)` choose v0=v_i. Then
`U(0,x_i+c(0)v_i)=0` and `U_eta` has birth at most eta^2.
Fix T and p,b,delta first. At a fixed classical stage remove the
inner cutoff, construct the actual law, and take its honest source
stop. Smoothing and sign errors can then be chosen arbitrarily small
within the same actual law construction. Native inner/outer limits
and any eventual small-T limit remain distinct.

## 5. Arbitrarily high source powers are compatible with contact convergence

First isolate the extra penalty source, taking s=0 and ignoring only
the separately vanishing smoothing/sign/birth errors. The source bound
and the pointwise penalty at a minimizing contact give

    E U(T)<=C T b^(sigma/p),
    E|v*-v0|^p<=C T b^(sigma/p-1),
    E|a*-Y|^2<=C delta T b^(sigma/p).                (P11)

For the contact estimates one uses a measurable minimizing selection
and the UNSMOOTHED U on the actual output law. The relation
`U<=2U_eta+2eta^2`, following (P4), accounts for finite smoothing;
its extra contribution must be divided by b or multiplied by delta
as appropriate. It vanishes when eta is chosen after b.

Let P>1 be any fixed finite exponent. For b=T^r, the two powers in
the first two bounds of (P11) are

    1+r sigma/p,       1-r(p-sigma)/p.

They respectively exceed P and zero whenever

    p(P-1)/sigma < r < p/(p-sigma).                  (P12)

Such an r exists exactly when `P<p/(p-sigma)`. For EVERY sigma in
(0,2) and EVERY finite P, choose

    0<epsilon_p<min(2-sigma,sigma/(P-1)),
    p=sigma+epsilon_p.

This meets the condition. One may then choose r strictly inside
(P12). The constant `1/(p-sigma)` is fixed once sigma and P are fixed;
it is not discarded. The conclusion is

    penalty source=o(T^P),
    velocity-contact p-moment=o(1),                 (P13)

simultaneously, with explicit algebraic rates. This works also when
sigma<1 and p<1. Therefore the quadratic certificate's near-order-two
threshold is not intrinsic to forecast inf-envelopes.

Statement (P13) does not include the original sT term. With that term,
the second bound becomes

    E|v*-v0|^p <= C[sT/b+T b^(sigma/p-1)+native errors/b]. (P14)

Any use of (P13) must pay those retained terms too.

## 6. Smooth concave capping of the actual normalized native fields

Use FCF32's original nonnegative fields F_i,j, with their SAME original
row and full receivers:

    b_* F_i,j <= a_j=A0 alpha+h_j+C M_j R_j^(-sigma),
    F_i,j(0,z_i)<=2delta_j,
    F_0,j+F_1,j>=s_alpha>0.                          (P15)

Their construction and original source validity are those of ZDH/FCF,
not inferred from their bounded hinges. Fix H>0. Choose a smooth
concave nondecreasing function eta_cap on [0,infinity), with

    eta_cap(u)=u for 0<=u<=1/2,
    eta_cap(u)=1 for u>=3/2,
    0<=eta_cap'<=1,
    eta_cap(u)>1/2 for u>1/2.

Such a function is obtained by integrating a smooth nonincreasing
derivative equal to one below 1/2 and zero above 3/2, chosen with
total integral one. Define

    g_i,j=eta_cap(F_i,j/(alpha H)).                   (P16)

Then 0<=g_i,j<=1 and its exact concave jump chain rule gives

    b_*g_i,j <= a_j/(alpha H),
    g_i,j(0,z_i)<=2delta_j/(alpha H).                (P17)

The discarded chain remainder is nonpositive. Explicitly it is
the integral of

    eta_cap(F'/alpha H)-eta_cap(F/alpha H)
       -eta_cap'(F/alpha H)(F'-F)/(alpha H) <=0.

This includes the true full receiving values F'. Local classical
regularity and subcritical receiving growth of F justify the chain
identity; the capped g is bounded. It can be extended smoothly to
negative arguments for a classical formula, but F never uses them.

For any fixed `0<h<1/2`,

    g_i,j<=h  implies  F_i,j<=alpha H h.             (P18)

Thus this capping preserves the raw O(alpha) low-contact scale that
the exact sharp native modulus can separate. Capping at the earlier
FCF width sqrt(alpha) instead leaves raw errors of order sqrt(alpha),
which do not give the same fixed-distance separation as alpha->0.

After the inner classical limit, the original source in (P17) is
`s=A0/H`. It is not zero. Applying the fractional forecast construction
gives, before smoothing errors and with its honest source stop,

    E U(T) <= birth + (A0/H)T
                         +C_(d,sigma,p)Lambda T b^(sigma/p),
    E|v*-v0|^p <= birth/b +(A0/H)T/b
                         +C_(d,sigma,p)Lambda T b^(sigma/p-1).
                                                               (P19)

These are the complete source/contact upper certificates. Their
constants retain H,p,b. With fixed H and b=T^r, the middle source
term has order T and does not satisfy `o(T^P)` for P>1. No smoothing
parameter or choice of p removes it.

## 7. Native geometric separation and the remaining closure question

ZBU32 supplies the exact same-time modulus
`|U_native(t,z)-U_native(t,z')|<=d0(z,z')^alpha`, with its specified
eighth-power kinetic metric d0. Its nonnegative original fields have
opposite-anchor barrier corrections of size at least `-c0 alpha`
and with a controlled spatial difference of order alpha times the
phase displacement. Consequently low contacts at the raw scale
`F_i<=alpha Hh` can be separated at a sufficiently small fixed metric
radius approximately `exp[-2Hh-2c0-constant]`; the precise original
barrier terms and receiver geometry must be retained when applying
the saved ZBU gap lemma. This paragraph is a pointer to that lemma,
not a replacement proof for arbitrary phase pairs.

The unresolved task is now sharper. The penalty contribution can be
made smaller than any fixed polynomial communication margin while its
contact error vanishes, for all sigma. The original normalized barrier
source A0/H and its geometry still have to be paid. One must compare
the ACTUAL low-contact populations under their selected forecast law,
including original source validity, honest exits, full receivers,
the contact displacement, and the native separation radius. It is not
enough to cite communication of the original physical positions or
to omit A0/H from (P19).
