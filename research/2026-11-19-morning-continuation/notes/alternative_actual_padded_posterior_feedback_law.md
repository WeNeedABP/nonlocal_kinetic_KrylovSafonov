# An actual common posterior-feedback law at each classical stage

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **PFC32**, version 1.1.
Status: constructive fixed-stage feedback theorem with explicit source,
current, padding, cutoff and fine-face costs. Independent audit requested.
The native original negative-conflict curvature remains unpaid.

This realizes a regularized version of NCR32 on one genuine common
physical law. No weak limit of conditional means is taken. The device is
a positive finite-proposal renewal fixed point, with a small explicit
auxiliary prior supplying a denominator floor and its own exact moment
equation. It is not a prior refit or a transfer of old-law source work.

## 1. Fixed classical inputs and a real stopped label

Fix one CPB classical stage W_j on a finite time strip [0,T], its
original source-valid phase box D_j, and its pointwise comparison row
k_j^* and residual h_j. Write

    q_lo=lambda/2, q_hi=Lambda+lambda/2,
    H_j=min(W_j,1-W_j), f_j=clip(W_j),
    a(t,z,w)=delta_w^2 H_j(t,z), r(w)=min(|w|^2,1).

The global classical cutoff W_j is bounded, with finite global
velocity Hessian at this FIXED stage. Denote bounds by M_j and C_j.
Their growth with j is retained below.

For every actual phase path let tau_j be its first honest exit from
D_j, including the true receiving overshoot, and set

    F_t=f_j(t wedge tau_j,Z_(t wedge tau_j)).          (PFC1)

The phase continues after this exit. F is frozen thereafter. Its
conditional mean at a current un-stopped phase need not equal f_j
there, and that distinction is kept in the construction.

Take a prescribed compact initial tagged law as in CPB. The tag I
does not enter the physical coefficient. It may be included as a
static coordinate for measuring native fidelity.

Choose a compactly supported phase cutoff 0<=chi_z<=1 equal to one
on the closure of D_j. Fix `0<rho<1/2`, `R>2` with `R>4 rho`, and
an even smooth mark cutoff 0<=chi_w<=1 which vanishes for
`|w|<=rho` and `|w|>=R`, and equals one on
`2 rho<=|w|<=R/2`. These cut off only the controlled EXCESS row.
The entire q_lo stable row, including all small and far marks, remains.

## 2. The observer and an explicit auxiliary prior

Fix a positive finite age interval `[h_f,H]`, a nonnegative integrable
weight omega(h), and `W_omega=integral omega`. Let K_h be symmetric
probability densities with, uniformly on this fixed interval,

    ||K_h||_infinity+||D_v^2 K_h||_L1 < infinity,
    integral (1+|z|^2)^m K_h(z) dz < infinity,          (PFC2)

where the phase dimension is n=2d and `m>n/2` is fixed. The positive
hard-cap causal observers of NQF32/HLS32/WNC32 satisfy these properties
on every such positive age interval. No bounds uniform as h_f tends
to zero are needed for the EXISTENCE theorem below.

Let nu_t be the actual additive kinetic q_lo law started with smooth
strictly positive density

    nu_0(z)=c_m(1+|z|^2)^(-m).

This is an explicitly prescribed auxiliary law, independent of the
real feedback law. Give every auxiliary particle label zero. For a
chosen padding mass delta>0 its total mass is delta. Put

    R_(t,h)=K_h*nu_t.

There is a constant c>0, depending on the displayed fixed strip and
observer interval, such that

    R_(t,h)(y)>=c(1+|y|^2)^(-m).                     (PFC3)

To verify this, write the additive phase as `S_t Z_0+N_t`, where
`S_t(x,v)=(x+t v,v)`, its determinant is one, and N_t is its integrated
stable noise. Uniform tightness on the finite time strip supplies a
ball on which N_t has probability at least one half. On that ball,
`nu_0(S_t^(-1)(y-N_t))` is bounded below by a fixed multiple of the
polynomial in PFC3. Convolving once more with K_h uses the uniform
positive mass of K_h in another fixed ball, which follows from PFC2.

The auxiliary law has its own exact full constant-row moment equation.
It is not declared to share the real feedback row. This distinction
will make its contribution to the current explicit in Section 7.

## 3. Posterior quantities for an arbitrary candidate joint law

Use an augmented state consisting of the physical phase, a flag
recording whether tau_j has occurred, and the stored label after
that stop. Before the stop the label is f_j(t,z). One may append I
as an unchanged coordinate; none of the coefficients below receives it.

For a probability measure M on this state space let mu be its phase
marginal and mu^F its first-label marginal. Thus `0<=mu^F<=mu`.
Choose a jointly Borel Radon--Nikodym version

    fbar_M(z)=dmu^F/dmu(z) in [0,1].

Such a version can be obtained from successive dyadic partition
averages and their measurable limiting derivative, setting an
arbitrary value in [0,1] on the exceptional null set. There is no
phase density premise.

At the fixed physical time t define

    P_M,h=K_h*mu, Q_M,h=K_h*mu^F,
    Ptilde_M,h=P_M,h+delta R_(t,h),
    u_M,h=Q_M,h/Ptilde_M,h in [0,1],
    G_M,h=K_h*u_M,h, B_M,h=K_h*u_M,h^2,
    c_M,h(z,w)=delta_w^2 B_M,h(z)
                         -2 fbar_M(z)delta_w^2 G_M,h(z),
    C_M(t,z,w)=integral omega(h)c_M,h(z,w)dh.          (PFC4)

The same actual candidate prior is used for every age. The padding
is fixed externally and is the same for all candidates. PFC2 makes
the full physical paired integrals finite on this positive age interval:
the backprojections have bounded velocity Hessian and are bounded.

Choose a fixed nondecreasing smooth theta:R->[0,1] such that
theta=0 on `(-infinity,0]` and theta=1 on `[1,infinity)`. For epsilon>0
define

    A_eps(t,z,w)=theta(-a(t,z,w)/(epsilon r(w))),
    B_eps,M(t,z,w)=theta(1+C_M(t,z,w)/(epsilon r(w))),
    q_M(t,z,w)=q_lo+Lambda chi_z(z)chi_w(w)
                                  A_eps(t,z,w)B_eps,M(t,z,w).    (PFC5)

The formula is used only at nonzero marks; its excess vanishes outside
the finite annulus. It is Borel, even in w, and lies in the fixed row
interval `[q_lo,q_hi]`. It has one physical-state argument z, with
no individual tag, stored label, or stop-flag argument. Those variables
influence only the unconditional actual moment measures in PFC4.

## 4. Weighted-L1 continuity is enough; no conditional-mean weak limit

Use total variation with its full signed-measure norm. For two candidate
joint measures M,N, their phase and first-label marginals obey

    ||mu_M-mu_N||_TV+||mu_M^F-mu_N^F||_TV
                                               <=2||M-N||_TV.

The elementary Radon--Nikodym inequality is

    integral |fbar_M-fbar_N| dmu_M
       <=||mu_M^F-mu_N^F||_TV+||mu_M-mu_N||_TV.      (PFC6)

Indeed with respect to a common dominating measure write the marginal
densities as p,q and the first moments as pa,qb, with a,b in [0,1].
The identity `p(a-b)=(pa-qb)+(q-p)b` proves the bound, including
sets on which one marginal vanishes. No pointwise continuity of
fbar in the phase is asserted.

The padding supplies the complementary estimate for the observed
posteriors. Since their denominators are at least delta R_(t,h),

    |u_M,h(y)-u_N,h(y)|
       <=C delta^(-1)(1+|y|^2)^m ||M-N||_TV.          (PFC7)

Here convolution differences are bounded by `||K_h||_infinity`
times the marginal total variations. For z in a fixed compact set,
integrating PFC7 against K_h(y-z) and using PFC2 gives

    sup_z |G_M,h(z)-G_N,h(z)|
      +sup_z |B_M,h(z)-B_N,h(z)|
                              <=C_comp delta^(-1)||M-N||_TV.   (PFC8)

The same bound applies on all points `z,z+(0,w),z-(0,w)` which
occur with chi_z chi_w nonzero, since this is a fixed compact set.
Combining PFC6--8 gives, uniformly on the controlled mark annulus,

    integral chi_z(z)|C_M(t,z,w)-C_N(t,z,w)| mu_M(dz)
                                      <=C_*||M-N||_TV.         (PFC9)

For example the conditional-mean term is bounded by
`8 W_omega integral |fbar_M-fbar_N|dmu_M`; the other terms use PFC8.
All constants are finite at the declared parameters. Their dependence
on delta, h_f, epsilon, rho, R and the phase cutoff is retained;
they are used only to construct the fixed-stage law.

Theta is Lipschitz and r(w) is bounded below by rho^2 on this
annulus. Therefore PFC9 also controls the integrated difference of
the excess rates q_M-q_lo and q_N-q_lo. This is the precise continuity
needed for a probability-kernel fixed point.

## 5. A positive renewal construction of the genuine law

Let S_(s,t) be the Borel Markov kernel of the following EXPLICIT
baseline on the augmented state: physical phase follows the additive
full q_lo kinetic stable process; the native label follows f_j until
its literal first source-box exit and is frozen at the actual exit
postvalue thereafter. An already stopped label remains stored. The
original tag, if present, stays unchanged. This kernel is defined
directly from the baseline paths and the honest hitting time. No
exit-time passage through a weak limit occurs.

Let

    Gamma=Lambda nu({rho<|w|<R}).

At a proposal time use the normalized stable mark law on this annulus.
From a candidate M, accept the physical velocity jump with probability
`(q_M-q_lo)/Lambda`. If accepted, update the live label to the actual
new f_j value, and freeze it if this jump is the first source exit.
An already stopped label remains unchanged. Rejections keep the state.
Call the resulting Markov proposal kernel J_(M,t), and put

    N_t(M)=M J_(M,t).

PFC9 implies the finite uniform bound

    ||N_t(M)-N_t(N)||_TV<=L_*||M-N||_TV.              (PFC10)

One way to see it is first to change the incoming measure at a fixed
Markov kernel, costing at most `||M-N||`, and then integrate the two
acceptance-probability differences against M. The latter is bounded
by a constant times PFC9, integrated over the finite proposal annulus.
The receiving update map itself is the SAME for both candidates.

On a short interval starting at t0 solve the positive renewal equation

    M_t=e^(-Gamma(t-t0)) S_(t0,t) M_t0
       + integral_t0^t Gamma e^(-Gamma(t-s))
                                    S_(s,t) N_s(M_s) ds.        (PFC11)

Markov kernels act here on measures. Every term is a nonnegative
measure and their masses sum to one. These are ordinary integrals
of probability kernels evaluated on Borel sets; no strong continuity
in the total-variation norm is required for a moving point mass or
a live-label graph.

The RHS is a contraction in the uniform-in-time total-variation
metric whenever `Gamma L_*(t-t0)<1`. Measurable probability-measure
curves form a complete space for uniform total-variation convergence:
the limit remains a probability kernel by setwise convergence and
countable additivity. Thus the positive Picard iteration converges.
Repeating on finitely many short intervals constructs one causal
probability curve M_t on [0,T]. Joint Borel versions used in PFC4
make all the kernels in this iteration measurable. PFC11 involves
only present and earlier measures, never a future-conditioned law.

Now FREEZE this deterministic curve and use its Borel physical row
q_(M_t)(t,z,w) in the actual finite-proposal interlacing construction
over the full additive q_lo baseline. This constructs a conservative
common physical law. Its augmented marginal curve M_actual satisfies
the corresponding LINEAR last-proposal renewal equation, with the
fixed kernels J_(M_s,s). The already constructed M_t satisfies that
same linear equation. Its uniqueness follows directly from the
total-variation integral inequality for bounded proposal rate.
Consequently

                         M_actual,t=M_t.             (PFC12)

This proves the self-consistency of every posterior in PFC4. There is
no posterior computed from a different trial law at the end. Once the
curve is fixed, the row is the same deterministic Borel function of
physical time, phase and mark for every original tag and every birth.
The augmented stored label is not an argument supplied to that row.

The phase has X'=V, the complete increment-even compensator q_M nu,
and no continuous martingale covariance. All moment and honest-exit
estimates coming from the fixed upper row q_hi remain available.

## 6. The original source on this SAME law

Before tau_j, chi_z=1. Put

    b=s(W_j)delta_w^2 W_j, g=b-a=R_fold,
    rho_C=1-B_eps,M in [0,1].

The source-extremal regularized row
`q_eps^*=q_lo+Lambda A_eps` differs from the ideal extremal row by
at most a paired source cost `Lambda epsilon r(w)`: if a<0, the
only error occurs when `|a|<epsilon r(w)`.

PFC5 is the convex combination of that row and q_lo with weight
`chi_w B_eps,M`. Apply NCR2/LRS5 to the two rows. The result is

    q_M a-k_j^* b
       <=-(lambda/4)(|a|+|b|+g)
          +Lambda chi_w rho_C b_-
          +Lambda(1-chi_w)b_-+Lambda epsilon r(w).    (PFC13)

Since rho_C vanishes on `C_M>=0`, its first adverse term is a
continuous soft version of the original negative conflict curvature.
Define its actual pre-exit history cost

    D_conf^eps=(Lambda/2) E integral_0^(T wedge tau_j)
                      integral chi_w rho_C (s delta_w^2 W_j)_-
                                                       nu(dw)dt. (PFC14)

It is bounded above by NCR6 for this same padded objective C_M.
It is not bounded above here by old-law source work.

The second adverse term in PFC13 has the deterministic FIXED-STAGE
bound

    E_cut<=C_(d,sigma,Lambda) T
                   [C_j rho^(2-sigma)+M_j R^(-sigma)],          (PFC15)

because `b_-<=|delta^2 W_j|`, the original smooth curvature is at
most C_j |w|^2 at small marks, and at most 4M_j on the full outer
tail. The cutoffs do not discard those physical marks: their q_lo
baseline remains and exactly this original-curvature debt is paid.

Let I_r=integral r(w)nu(dw)<infinity. The paired regularization
error is at most `C Lambda epsilon T I_r`. Applying the actual
folded Tanaka argument and the first-moment clipping lemma of NCR32
on the constructed law gives

    E integral_live (A_W+A_fold+R_fold) dt
      +sup_t E|F_t-I|+E TV(B^F)+E[M^F]_T
       <=C[e_j+D_conf^eps+E_cut+epsilon T I_r].        (PFC16)

The notation `R_fold` in the integral denotes its full mark integral.
All original PDE tangents, true receivers and exit postvalues have
the same meaning as in NCR5--12. At each fixed j the integrals are
well defined; their useful uniform estimate still depends on PFC14.

## 7. Exact padded current and its explicit error

For the actual real law let

    R_delta(t,h)=E_real F_t^2
                         -integral Q_h^2/(P_h+delta R_(t,h)).    (PFC17)

This is the unnormalized posterior variance of the explicit mixture
of real particles and delta auxiliary particles with label zero.
It is not asserted that the two components have a common row.
Their exact moment equations suffice. If R_real is the ordinary
real-prior Bayes risk, then

                  0<=R_delta-R_real<=delta.           (PFC18)

Indeed the difference is bounded by `delta integral R_(t,h)`, using
`Q_h/P_h<=1`, with the zero-density convention included.

Both real and auxiliary rows contain the SAME full q_lo baseline.
Only real particles have the nonnegative excess beta=q_M-q_lo.
The frozen-label physical current in the risk is therefore exactly

    J_delta(t,h)=q_lo D_(0,delta,h)
                 +(1/2) integral beta(t,z,w)c_M,h(z,w)
                                                       mu_t(dz)nu(dw),
    D_(0,delta,h)=integral (P_h+delta R_(t,h))(y)
                         |u_h(y+(0,w))-u_h(y)|^2dy nu(dw).      (PFC19)

This follows either by the paired integration by parts or by splitting
the two mass/first-moment equations into their constant baseline and
real excess. The excess first moment uses the ACTUAL real conditional
mean fbar_M, exactly as in PFC4.

The excess vanishes when `C_M<=-epsilon r(w)`. Where C_M is
negative and the excess is nonzero, `C_M>=-epsilon r(w)` and
`0<=beta<=Lambda`. Hence

    integral omega(h)J_delta(t,h)dh
       >=q_lo integral omega(h)D_(0,delta,h)dh
                             -(Lambda/2)epsilon I_r. (PFC20)

Neither an inverse copy age nor a coefficient-potential mark trace
appears in this current error. The same one row is used at every age.

For a transport-paid hard-cap observer, its state-independent vertical
birth row b_h is subtracted from BOTH exact prior components. If
`b_h<=a_birth<q_lo`, the baseline in PFC20 becomes at least
`q_lo-a_birth`. The own-observer nonnegative dissipation is retained
in its exact physical-time/age identity.

The auxiliary particles have the constant zero label, so their live
source is zero. For the real stopped label, NBC's same-kernel Jensen
bound controls the mixed source energy by `q_hi D_(0,delta,h)`.
Choose its Young parameter using `q_lo-a_birth` and q_hi. PFC16 then
pays the integrated native source by

    C W_omega[e_j+D_conf^eps+E_cut+epsilon T I_r],      (PFC21)

in addition to the explicit `C epsilon T I_r` current error.
All physical rectangle faces and actual source exits are still kept.
The padding changes any risk face by at most delta per its face weight.

## 8. Fine-face order and exact remaining obligation

At fixed j, f_j is bounded and globally uniformly continuous in phase,
uniformly on the compact physical time strip. Let omega_j be such a
modulus. For a copy displacement E_h with law K_h, the actual stopped
label agrees with f_j(t,Z_t) before the honest exit. Therefore an
ordinary estimator bound gives, uniformly over EVERY actual phase law
in the row window,

    R_real(t,h)
       <=2 P(tau_j<=t)+2 E[omega_j(|E_h|)^2].         (PFC22)

For the causal observers, E_h tends to zero in probability as h
decreases. The second term tends to zero. The padded risk adds at
most delta. Thus a positive fine floor can be selected at the fixed
classical j BEFORE constructing the feedback law, with a desired
small fine-face error; the bound does not depend on that unknown law.
No circular choice of floor from its final posterior is needed.

This is a FIXED-STAGE existence device. A choice h_f=h_f(j) obtained
only from the classical modulus does not by itself satisfy a prior
native limiting order that sends j to infinity at fixed alpha and
fixed age parameters. In particular W_omega may diverge when its
interval or weight follows h_f(j). An application must either supply
a fine-face schedule uniform in that required classical limit, or
prove the complete j-dependent schedule and every weighted error
jointly. The existence theorem supplies neither assertion for free.

Likewise rho can be made small and R large at that fixed j to make
PFC15 arbitrarily small; epsilon and delta may be prescribed small.
The renewal construction constants may then be very large, but remain
finite and do not multiply PFC16, PFC20, or PFC21. This is an existence
argument, not a uniform computational complexity assertion.

The construction makes NCR's repaired experiment actual, with explicit
approximations. Its unresolved mathematical resource is still the
same-history ORIGINAL negative conflict curvature PFC14, uniformly
in whatever native/age parameters are required. A bound making
`W_omega D_conf^eps` vanish, together with the retained genuine
rectangle/coarse-face argument, would be a further theorem. No such
bound follows from this construction alone.

## Sources and provenance

- NCR32, `alternative_native_conflict_curvature_history_interface.md`,
  `7bcc66dbb9f1842c82728ef53a47f244c3ecb7a1`, independent audit
  `cce39815ab3d13cb533d3a9de4dbe10c11e5600e`.
- CPB v2,
  `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- NBC32, `native_brier_current_and_source_absorption.md`,
  `7715d914075df2823ed03ce922c273fa4f9610ba`.
- NQF32, `alternative_nonstable_causal_exact_convolution_factor.md`,
  `25eef00f7e38a093d58ed686a7d24bec6afdd986`; HLS32,
  `alternative_hardcap_logarithmic_relative_derivatives.md`,
  `45888cc3a772c172f21c440acb256128158c01d1`; WNC32,
  `alternative_weighted_nonstable_causal_observer.md`,
  `85a63eb7cddd28257d51c9645cc369ec78010a38`.

This does not assert a phase density for the arbitrary native class.
The authoritative target and the fixed 13:15:45 UTC deadline remain
unchanged.

Version 1.1 adds only the explicit native-limit-order qualification
following PFC22. The fixed-stage construction and every displayed
estimate are unchanged from version 1.
