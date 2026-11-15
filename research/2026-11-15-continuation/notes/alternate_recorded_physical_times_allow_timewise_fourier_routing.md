# Recorded physical times allow arbitrary timewise Fourier routing

Date: 2026-11-15 UTC.
Authors: `/root/independent_route` and `/root`.
Abbreviation: **PTF**, version 1.
Status: complete finite-class extension; fresh audit requested.

Provenance: `/root/independent_route` proposed recording physical
interaction times after the first interaction, so that time-dependent
phase centers and routing become recorded-output data. Both authors
independently derived the shifted first-clock reference and its one-time
negative-width cost. The rest uses the jointly developed WPI method.

## 1. Precise finite class

Keep the complete normalized stable measure nu_sigma, 0<sigma<2,
global transport X'=V on R_x^d times R_v^d, and 0<=epsilon_*<a_0.
Fix a FINITE number J of templates. The vectors

    xi_j(r), zeta_j(r) in R^d

are arbitrary finite-valued Borel functions of physical time r. On a
spatial torus require xi_j(r) in Z^d. Let a_j(r,w) be complex Borel
functions, even in w, with the TIMEWISE bound

    sum_(j=1)^J |a_j(r,w)| <= 1.                 (PTF1)

Assume one even physical set B with nu_sigma(B)<infinity contains the
supports of all a_j(r,.) at all relevant times. Define

    q(r,x,v,w)=a_0+epsilon_* Re sum_j a_j(r,w)
                    exp(i[xi_j(r).x+zeta_j(r).v]).             (PTF2)

This is one real, original-even row between a_0-epsilon_* and
a_0+epsilon_*. Its full stable baseline remains outside B. In contrast
to MTE, no time-independent envelope family with summable suprema is
assumed, and both phase centers may change arbitrarily in time.

The finite physical support gives a bounded finite-rate perturbation
of the stable baseline. Removing the baseline's finite B-jumps and
replacing them by state-dependent B-proposals constructs the actual
law directly, even for merely Borel time coefficients and centers.
The proposal rate is bounded by (a_0+epsilon_*)nu_sigma(B). No uniform
bound on the centers or their time variation is used in the estimates.

For every initial finite signed phase measure of TV at most M and
every h>0, the actual spatial characteristic function satisfies

    integral_h^(2h)|Phi(t;k)|dt <=C M(1+|k|)^(-gamma),
    integral_h^(2h)|Phi(t;k)|^2dt <=C M^2(1+|k|)^(-gamma),      (PTF3)

for structural C<infinity and gamma>0 depending only on
d,sigma,a_0,h,epsilon_*/a_0. They are independent of J, nu_sigma(B),
all frequencies, and all time/mark oscillations. For positive initial
measures, the same exponent gives

    integral_h^(2h) sup_x mu_t^X(B_r(x))^2dt <=C M^2 r^gamma. (PTF4)

These remain single-frequency and small-ball bounds. No general
measurable-row, infinite-activity, infinite-library, spatial density,
overlap, or Holder conclusion is included in this version.

## 2. Exact physical-time frequency geometry

Write the ordered physical interaction times as

    t=r_0>r_1>...>r_K>r_(K+1)=0.

For a signed word, define the recorded prefix data

    S_l=sum_(i<=l)e_i xi_(j_i)(r_i),
    Z_l=sum_(i<=l)e_i[zeta_(j_i)(r_i)+r_i xi_(j_i)(r_i)],
    H_l=k+S_l.

On its older free interval, the exact velocity Fourier frequency is

    eta_l(r;t)=t k+Z_l-rH_l, r_(l+1)<=r<=r_l.    (PTF5)

At an interaction r_i the spatial shift is e_i xi_(j_i)(r_i) and
the velocity shift is e_i zeta_(j_i)(r_i). Substituting in PTF5 verifies
both shifts exactly. No derivative of either center appears.

Evenness and the real-part decomposition give the same factor 1/2 per
signed interaction as DWG. Put gamma_j(r,w)=|a_j(r,w)|. The absolute
physical symbol is bounded by

    A_j(r,eta)=integral gamma_j(r,w)[1-cos(eta.w)]nu_sigma(dw),
    sum_j A_j(r,eta)<=|eta|^sigma.                (PTF6)

Consequently the actual time-ordered expansion has positive majorant

    W_K(t,k)=sum_words integral 2^(-K)
       product_i A_(j_i)(r_i,eta_(i-1)(r_i;t)) exp(-a_0 J) dr,
    J=sum_(l=0)^K integral_(r_(l+1))^(r_l)|eta_l(r;t)|^sigma dr. (PTF7)

It satisfies |R_K|<=M W_K and W_K<=a_0^(-K). The bounded finite-rate
perturbation supplies this actual mild expansion. Absolute convergence
of the positive amplitude majorant at epsilon_*<a_0 is uniform in its
physical activity.

The key distinction from a backward-age history is that r_i is now
recorded. All time-dependent centers and routing weights evaluated at
r_i are therefore output data, independent of the latent observation
time t after the history is fixed.

## 3. Subsequent clocks have the same Whitney reference structure

Fix epsilon_*<c<a_0 and retain the reserve d_0=a_0-c. After at least
one interaction, the current physical time r_prev, S,Z,H are recorded.
A further backward waiting duration s has r_new=r_prev-s and

    eta(r_new;t)=y(t)+sH,
    y(t)=t k+Z-r_prev H.                         (PTF8)

Thus its full affine c-clock is exactly HTI's joint holding/physical-mark
kernel. Its effective radius is

    R(t)=|t k+Z-r_prev H|+|H|^[1/(1+sigma)].

Apply WPI's dyadic Whitney partition to a recorded external-time
interval I. Here the affine slope is k, which is nonzero for the
frequencies under consideration. On a chosen leaf J, use the slower
product reference Q_(inf_J R/2); its likelihood domination is bounded
by a structural D, exactly as WPI6--10.

Sample s,w from this reference and record r_new=r_prev-s. Retain only
r_new>0. Given r_new,w, choose j with probability gamma_j(r_new,w),
kill the word with the remaining probability, and choose a fair sign.
All of these routing decisions are functions of recorded output only.
In particular the time dependence of gamma_j does NOT reweight t inside
J. The centers used for the next prefix are also recorded-output data.

The new physical time is below r_prev, while every t in the current
interval is already above r_prev. Hence there is no further t-dependent
horizon clipping at these subsequent steps. The reference posterior
remains uniform on the selected Whitney leaf.

The only exceptional stage is the first interaction, whose starting
physical time is t itself. It is handled next.

## 4. Exact first-clock reference and its one-time width cost

Fix N=|k|>=1, and put

    L_N=N^[-sigma/(1+sigma)], R_N=N^[1/(1+sigma)],
    R_N^sigma=1/L_N.

Partition [h,2h] into equal cells J=[a,b] of length ell_0 satisfying

    (1/2)min(h,L_N)<=ell_0<=min(h,L_N).

For t in J, the true first physical time is r=t-s, where s>=0 is the
first backward waiting age. Its exact joint kernel is

    c[1-cos((t-r)k.w)]
       exp[-c N^sigma(t-r)^(1+sigma)/(1+sigma)]1_(r<t)
                                                   dr nu_sigma(dw). (PTF9)

HTI's product domination at y=0,H=k gives K(s,dw)<=C_0 Q_(R_N)(s,dw).
Use instead the COMMON cell reference Q_b: draw z>=0 and w with
Q_(R_N)(dz,dw), then put r=b-z. On the true support,

    z=s+(b-t), 0<=b-t<=ell_0<=L_N,
    Q_(R_N)(s,dw)<=exp(kappa)Q_(R_N)(z,dw).       (PTF10)

The physical-mark factor is unchanged, and the exponential waiting
density gives the displayed exact shift factor. Thus the true first
kernel is dominated by D_1 Q_b with structural D_1=C_0 exp(kappa).
The reference is independent of t inside J.

Record r,w and route its label with gamma_j(r,w), after retaining
0<r<t. The reference posterior is uniform on

    I_1=J intersect (r,infinity).                (PTF11)

The condition r>0 and the label probabilities depend only on the
recorded output. The other condition t>r is exactly the interval
intersection in PTF11. If p_survive=length(I_1)/ell_0, its contribution
to a negative-width moment is p_survive^(1-beta)ell_0^(-beta), not
ell_0^(-beta)/p_survive^beta with the retained mass discarded.

It follows that, for 0<beta<=1/2,

    E_Q[1_alive ell_1^(-beta)] <=ell_0^(-beta)
                                               <=C_h L_N^(-beta). (PTF12)

This initial loss is paid once. It is the cost of recording the first
physical time, which reveals the terminal time to the natural kinetic
waiting scale. No such loss is repeated at later interactions.

## 5. Exact reference and likelihood invariants

Combine the first reference with the subsequent Whitney references.
Let ell_j be the alive recorded interval width. WPI's leaf entropy
constant C_beta satisfies C_beta<=exp(C beta). For j>=1,

    E_Q[1_alive ell_j^(-beta)]
                                  <=C_h L_N^(-beta) C_beta^(j-1). (PTF13)

The proof is WPI's conditional interval calculation; subsequent
physical-time retention is output-only and can only reduce the mass.

Augment the true positive clock with exactly the same cell labels and
recorded physical outputs. With D_*=max(D,D_1,1), the joint likelihood
L_j of its alive history and t relative to Q satisfies, for every p>1,

    E_Q L_j^p <=D_*^[(p-1)j].                   (PTF14)

This is proved conditional on the complete previous information,
including t, using the pointwise domination and the fact that a true
retained transition has mass at most one. It does not assume that the
true time posterior is uniform. Arbitrary actual time-dependent
routing does not appear in the likelihood ratio, because the identical
output-dependent routing is used on both sides.

## 6. Long intervals now always localize external time at frequency k

Partition the order-K simplex by a free interval of length at least
t/(K+1). For a piece with j>=1 interactions preceding it, PTF5 and
affine norm equivalence yield

    J>=b_K[|H_j|^sigma+|t k+Z_j|^sigma],
    b_K>=b_(sigma,h)(K+1)^[-(1+sigma)].          (PTF15)

Use exp(-d_0J) to extract this localization before dropping the simplex
restriction. Sum the older suffix with the exact c-clock row bound,
which remains valid for the time-dependent positive routing PTF6.
The remaining prefix is c^(-j) times its true retained probability,
exactly as in WPI16.

For ANY fixed reference history, t is uniform on I_j and the coefficient
of t in t k+Z_j has norm N. Therefore, for a conjugate pair p,p'>1,

    E_Q[ exp(-p'd_0 b_K|t k+Z_j|^sigma) | history]
       <=min{1,C(K+1)^[(1+sigma)/sigma]/(N ell_j)}.

There is no small-|S| versus large-|S| dichotomy. Raising the last
ratio to beta and using PTF13 gives

    E_Q[1_alive localization^p']
       <=C_h(K+1)^[beta(1+sigma)/sigma]
                         N^(-beta)L_N^(-beta) C_beta^(j-1).

Holder with PTF14 now gives the true prefix expectation at most

    C_h(K+1)^[beta(1+sigma)/(sigma p')]
          N^(-gamma)(D_* C_beta)^(j/p'),
    gamma=beta/[(1+sigma)p']>0.                 (PTF16)

The exponent uses exactly N^(-beta)L_N^(-beta)=N^[-beta/(1+sigma)].
For j=0, the long first gap gives the stronger baseline exponential
exp[-c_h d_0 N^sigma(K+1)^[-(1+sigma)]], which obeys a bound of the
same form after enlarging a polynomial factor in K.

Consequently, for a structural finite exponent P,

    integral_h^(2h) W_K(t,k)dt
       <=C_h c^(-K)(K+1)^P (D_* C_beta)^(K/p') N^(-gamma). (PTF17)

Fix beta=1/4 and take p' sufficiently large that

    (epsilon_*/c)(D_* C_beta)^(1/p')<1.

All orders in the actual expansion are then summable. This proves the
L1 estimate in PTF3. Actual Markov contraction |Phi|<=M proves its L2
estimate. The free case epsilon_*=0 and bounded frequencies follow
directly from the baseline/contraction bounds.

## 7. Small balls, rescaling, and the exact remaining restrictions

The positive sinc/Fejer argument from WPI applies unchanged. Since
gamma<d, averaging (1+|k|)^(-gamma) over a frequency box of side N
costs N^(d-gamma), giving PTF4 with the same exponent.

The class PTF1--2 is closed under the kinetic/Galilean change of scale:
the new centers are the corresponding linear combinations of the old
centers at the rescaled physical time; the phase generated by the base
point is absorbed into a_j. Absolute values are unchanged, so PTF1 is
preserved. The common physical support rescales and remains finite in
stable intensity. The restarted small-ball bound therefore has the same
kinetic scaling as WPI20.

This proof removes the fixed time-envelope and fixed phase-center
requirements of MTE for the finite family and finite physical support
stated here. It does not turn a bounded arbitrary state-dependent row
into a Fourier representation with a uniformly bounded total variation.
It also does not pass to infinite physical activity or to a general
continuous Fourier measure in this version. Those passages require
their own exact representation and actual-law justification.

The reference still depends on the observed output frequency k. The
conclusion is power nonconcentration, not a common Fourier-block norm,
arbitrary-set absolute continuity, colored-law overlap, or the complete
Holder target.

## Exact inputs

- WPI v1, `alternate_whitney_reference_intervals_give_full_law_spatial_power_nonconcentration.md`,
  blob `2973016110a34394105d2222f94bbc72d4601e3b`.
- HTI v1, `alternate_full_affine_holding_transitions_have_bounded_external_time_information.md`,
  blob `0b8044d177f4f4d61410c673bde3827a345b3464`.
- DWG v1, `alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
  blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`.
- MTE v1, `lag_fixed_positive_mark_envelopes_allow_arbitrary_time_coefficients.md`,
  blob `9fabdc59f96d7ca4a7ddca780af55255cd94c800`, for comparison of the
  earlier fixed-envelope scope; its exclusion is not silently overridden
  without the new physical-time reference argument above.
