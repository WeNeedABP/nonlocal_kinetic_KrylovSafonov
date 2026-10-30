# Ancient dilation does not pay the soft-selector forward comparison

Date: 2026-10-30. Author: `/root/sharp_current`.
Status: checked exact estimate and failed closing attempt; independent
audit requested. The unrestricted target remains unresolved.

This note records two distinct obstructions in a tempting large-horizon
argument. The first occurs before any spatial-classifier passage: the
soft selector's time threshold or its accumulated positive source cancels
the proposed large-mark gain. The second is the explicit deterioration
of the sharp classifier under dilation. Neither is an actual-law
counterexample to a better signed estimate.

## ASD1. Exact soft control and its source

Use the full ancient STF/STE field U_alpha, both original sharp anchors,
the prescribed initial tag I, and the stable moment hypotheses of AHB.
Put e=1-2I, m=(lambda+Lambda)/2, a=Lambda/2, and
H(r)=max(-1,min(1,r)). Let eta(t)>0 be continuous on each finite
interval. Let h(w)>0 be even, continuous away from zero, and satisfy

    K_h=integral h(w)|w|^(-d-sigma)dw<infinity.

Consider the complementary soft row

    q_alpha(t,z,I,w)
       =m-a e H(D_w U_alpha(t,z)/(alpha eta(t)h(w))).   (ASD1.1)

It remains in [lambda/2,Lambda+lambda/2]. This tag-dependent version
is sufficient to test the proposed forward estimate and avoids
confusing NCF's global D_w G payment with its active D_w U payment.
The common-state SSN row agrees with the corresponding complementary
row on the active tagged cap; it has the same threshold/source issue.

For every original row k in [lambda,Lambda], direct algebra gives

    e(q_alpha-k)D_w U_alpha
       <=-(lambda/2)|D_w U_alpha|
                          +(a/4)alpha eta(t)h(w).     (ASD1.2)

Indeed, with delta=alpha eta h,
|x|[1-min(|x|/delta,1)]<=delta/4. The paired generator contributes
one half, so its positive source is

    s_alpha(t)=(a/8)alpha K_h integral_0^t eta(s)ds.

The usual finite-annulus likelihood construction and continuous-field
passage from CER/TSC give

    Y=I+eU_alpha=Y_0+N+s_alpha-A,
    dA >=(lambda/4)integral |D_wU_alpha|nu(dw)dt,      (ASD1.3)

with A increasing. The deterministic ancient overshoot estimate in AHB
holds on this new law because its stable upper bound is unchanged.
Consequently, writing

    L_alpha(T)=[1+log(2+T)](2+T)^(alpha/sigma),
    H_eta(T)=integral_0^T eta(t)dt,

the paid curvature estimate is

    E integral_0^T integral |D_wU_alpha|nu(dw)dt
         <=C alpha[L_alpha(T)+K_h H_eta(T)].         (ASD1.4)

The same conclusion follows already at every finite-annulus stage,
uniformly in that annulus, and suffices for the estimate below.
The source term K_h H_eta is mandatory. AHB's hard-sign law has no
such soft-source term, but its row does not satisfy a linear bound
by |D_wU_alpha|/(alpha eta h).

For SSN/NCF, eta(t)=(1+t)^(-1) was chosen precisely so that the
source grows only logarithmically. It cannot be deleted from the
selector denominator while retaining that logarithmic budget.

## ASD2. The exact large-horizon forward estimate

Let T>=1, R=T^(1/sigma), and let phi(s,x,v) be a fixed bounded smooth
test with bounded velocity Hessian. Define its original-coordinate
version

    phi_T(t,x,v)=phi(t/T,x/R^(1+sigma),v/R).

Then, uniformly in departure and time,

    |D_w phi_T|<=C_phi min(|w|^2/R^2,1).

For an admissible threshold h put

    B_phi(R,h)=sup_w [sup_(s,x,v)|D_w phi(s,x/R^(1+sigma),v/R)|/h(w)].

Equivalently the numerator is the supremum of the paired increment
of phi with normalized velocity mark w/R; the position scaling does
not affect that supremum. If this quantity is infinite, the following
absolute comparison supplies no bound. Otherwise, with
eta_min(T)=inf_(0<=t<=T)eta(t)>0, the selector gives

    |E integral_0^T I_i(L_q-L_m)phi_T dt|
      <=C B_phi(R,h) alpha^(-1)
                  E integral_0^T eta(t)^(-1)
                                integral |D_wU_alpha|nu(dw)dt
      <=C B_phi(R,h)
             [L_alpha(T)+K_h H_eta(T)]/eta_min(T).   (ASD2.1)

Here I_i is either initial tag indicator. The estimate is on the SAME
soft-controlled law. There is no missing time-normalization factor:
the left side equals the collision-generator defect integrated over
unit normalized time for the kinetically rescaled law, since R^sigma=T.

For the useful explicit threshold

    h_beta(w)=|w|^2,     |w|<=1,
              |w|^beta, |w|>1,       0<beta<sigma,

one has K_h finite and B_phi(R,h_beta)<=C_phi R^(-beta).
To check it, split marks into |w|<=1, 1<|w|<=R and |w|>=R;
the respective ratios are bounded by R^(-2),
R^(-2)|w|^(2-beta), and |w|^(-beta).

If eta(t)=(1+t)^(-1), (ASD2.1) is therefore at best the paid bound

    C T^(1-beta/sigma)[L_alpha(T)+log(1+T)].          (ASD2.2)

If eta is instead identically one, the source contributes K_h T and
the bound becomes

    C T^(-beta/sigma)[L_alpha(T)+T].                 (ASD2.3)

Neither tends to zero as T increases, because beta<sigma. In particular
the expression T^(-beta/sigma)log T proposed in the closing attempt
mixes the HARD law's logarithmic budget with the SOFT law's linear
selector bound, omitting either eta(t)^(-1) or the positive source.
That expression is not an established forward estimate.

## ASD3. The same source debt survives optimization of the threshold

This observation is about the displayed absolute-majorant method,
not a lower bound on the actual signed defect. For any positive eta,

    H_eta(T)/eta_min(T)>=T.

Thus adjusting the time threshold cannot make the source contribution
to (ASD2.1) smaller than C T K_h B_phi(R,h) at the level of that bound.
Allowing a scale-dependent mark threshold h does not force this
majorant to zero either. Write

    M_phi(w)=sup_(s,x,v)|D_w phi(s,x,v)|.

For a test with nontrivial velocity dependence, the finite quantity
C_phi^*=integral M_phi(w)nu(dw) is strictly positive. By definition
of B_phi and stable scaling,

    K_h B_phi(R,h)
       >=integral M_phi(w/R)nu(dw)
        =R^(-sigma) C_phi^*.

Consequently

    T K_h B_phi(R,h)>=C_phi^*>0,                    (ASD3.1)

because T=R^sigma. Even an optimized h tied to the particular test
therefore leaves a scale-invariant source term in this method. The
true signed forward defect might still cancel; (ASD3.1) only shows
that the uniform ratio times total-curvature estimate does not prove
such cancellation.

## ASD4. Independently, the fixed-scale spatial classifier is not uniform

Read in full: LSP,
`../../limiting_spatial_label_partition_20261027a.md`,
`fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, and OLU,
`../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md`,
`dff516979027fa63cb85d0d789f7e5fd17514f06`.

Their hypotheses use an UNIFORM constant in

    |b_alpha(t,z)-b_alpha(t,z')|<=exp(C_1 alpha)d_k(z,z')^alpha,

and optional/source deficits bounded by an UNIFORM C_0 alpha.
After the dilation above, the modulus is instead bounded by

    exp(C_1 alpha) R^alpha d_k(z,z')^alpha.

For the common receiver mean, its low/high levels with tolerance
epsilon are therefore separated only at scale

    r_epsilon
       >=R^(-(1+sigma))
          exp[-(1+sigma)C_1-4(1+sigma)epsilon/alpha]. (ASD4.1)

The logarithmic factor in the ancient optional deficit also becomes
C_0(T)=O(log T) in the favorable hard-sign or decaying-soft-threshold
case. The LSP/OLU classifier can exploit noise exp(-s) only when s is
larger than a structural multiple of log R; its receiver error includes
the ratio C_0(T)/(s-C log R), with the original count/tail factors.
It supplies no uniform bound tending to zero at each fixed s when
T tends to infinity.

Choosing T=T_alpha slowly enough that alpha log T_alpha->0 makes
the modulus coefficient R^alpha tend to one and the unscaled deficits
tend to zero. Those facts do not restore the required 1+O(alpha)
coefficient or O(alpha) deficit with uniform constants. Raising the
modulus to the reciprocal power 1/alpha in (ASD4.1) retains the entire
factor R^(-(1+sigma)). Replacing alpha by alpha log T also does not
repair the hypothesis: at distances below one, d^alpha is larger,
not smaller, than d^(alpha log T).

A static diagnostic makes this distinction exact. Let R_n tend to
infinity with alpha_n log R_n tending to zero, set
delta_n=R_n^(-(1+sigma)), let I be a fair bit and X_n=delta_n I.
The clipped ramp b_n(x)=clip_[0,1](x/delta_n) has

    |b_n(x)-b_n(y)|<=R_n^alpha_n |x-y|^(alpha_n/(1+sigma)),
    b_n(X_n)=I.

The coefficient tends to one and the bit deficit is zero. Yet X_n
tends to zero and the limiting current position loses the bit.
This is only a classifier diagnostic, with no stable dynamics; it
shows why replacing the precise LSP modulus by 1+o(1) is invalid.

## ASD5. Exact remaining mathematical opportunity

The ancient window is real and useful, but it does not by itself turn
the paid one-field curvature into a vanishing tagged scalar forward
defect. A successful continuation needs a SIGNED cancellation or a
different action estimate that avoids (ASD2.1)'s artificial-source
payment, and a uniform information-retention argument if an additional
large dilation is taken. This note supplies neither and makes no
resolution claim.

Dependencies: AHB, `current_ancient_horizon_curvature_budget.md`,
`1f03dfed40ed048469ae409ca9921d6bc36be82c`; NCF,
`current_common_state_narrow_cap_field.md`,
`4590b4f1ea7698d90135d2d112aff62c77958577`; SSN,
`current_saturated_selector_narrow_caps.md`,
`bf8d3eeedd4af68b9520c275a3cb1a452ccefc33`; and the LSP/OLU sources
identified above. The initial promising comparison and its time-weight
correction were independently raised by `/root` during this check.
