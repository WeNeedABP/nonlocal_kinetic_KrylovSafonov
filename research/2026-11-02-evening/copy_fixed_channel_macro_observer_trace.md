# A fixed removed channel gives an inverse-logarithmic full-observer trace

Date: 2026-11-02. Author: `/root/copy_current`, following `/root`'s
first-channel proposal. Status: complete auxiliary derivation; independent
audit requested. The law in this note is the explicitly defined RESIDUAL
law Q, not the original law P. The unrestricted target remains unresolved.

The finite-channel construction, its first-order receiver payment, and
its O(alpha) live source are inherited TCR/LSP results. The new application
is a global C/log(1/h) trace for the full macro observer, retaining its
observed velocity. This avoids MCT's cap logarithms by changing the law
once and paying that change. It is not an improvement of the spatial-only
trace and is not a full-phase energy estimate.

## FCT1. Exact inherited inputs and the one fixed new law

Use the original MRP sharp family on a fixed finite [0,T], after any
spatial reflection: X'=V, original predictable even row K_t between
lambda nu and Lambda nu, nu(dw)=|w|^(-d-sigma)dw, and original continuous
profile U_alpha. The initial binary I remains in the filtration. Its
true square-integrable martingale M_t=U_alpha(t,X_t,V_t) satisfies

    E_P|M_T-I|<=C alpha,       E_P[M]_T<=C alpha.

For F=clip_[0,1] U_alpha the inherited decomposition is

    dF(t,Z_t)=dN_t+dB_t,
    E_P TV(B)<=C alpha,
    sup_t E_P|F(t,Z_t)-I|<=C alpha,
    E_P integral Gamma_K F dt<=C alpha.              (FCT1)

B is continuous predictable finite variation; the deterministic F has
the unchanged sharp same-time modulus. There is no phase-density or
Markov-uniqueness hypothesis.

Fix ONE independent reference pair (G_x,G_v). Its velocity marginal has
an EVEN probability density q with

    q(w)<=C_q |w|^(-d-sigma),
    E|G_x|^delta<infinity for some fixed delta>0.     (FCT2)

The coordinates may be dependent. The triangular SSD3 macro copy in
MVC1 is one such fixed pair. Choose a fixed eta>0 so that

    J(w)=eta q(w)<=(lambda/2)|w|^(-d-sigma).

Mark the ACTUAL jumps by independent uniforms with acceptance J/K_t,
and let L_t count selected jumps. Its compensator is eta dt. Since J is
finite, the marking is defined by increasing annuli and their consistent
union if necessary. The bounded density martingale

    D_t=exp(eta t)1_{L_t=0},
    dQ/dP=D_T                                             (FCT3)

has mean one and preserves the entire initial tagged law. Under Q the
actual residual row is K_t-J, between (lambda/2)nu and Lambda nu. Its
symmetric truncation drift remains zero because J is even. A first
moment of J at infinity is not required. Spatial transport and absence
of continuous velocity covariance are unchanged. For every nonnegative
path functional A,

    E_Q A<=exp(eta T) E_P A.                         (FCT4)

These are precisely TCR2 and LSP2's finite-J extension. XIH4 separately
explains how to retain this same channel through the original classical
realization when that additional approximation interface is needed.
No independence of the selected count from future residual controls is
asserted, and no new Markov selection is made.

## FCT2. The first actual selected jump pays the full receiver

Let tau be the first selected jump. Optional sampling of the ORIGINAL
P martingale, at its actual postjump value, gives

    E_P[1_{tau<=T}|U_alpha(tau,Z_tau)-I|]
                                      <=E_P|M_T-I|<=C alpha.

Compensating this first event exactly, and using the density D_t before
the event, yields

    eta integral_0^T exp(-eta t)
       E_Q integral q(w)|U_alpha(t,X_t,V_t+w)-I|dw dt
                                                   <=C alpha. (FCT5)

All receiving marks are retained; neither a velocity cutoff nor a cap
flag occurs. Removing the fixed discount and clipping give

    integral_0^T E_Q|F(t,X_t,V_t+G_v)-I|dt<=C alpha. (FCT6)

This is the same first-order receiver payment already proved by TCR3
and LSP2.3 through their discounted binary-deficit identity. FCT5 records
the equivalent first-actual-event proof for the unmodified original U.
The marked extension retains the original martingale filtration, so
optional sampling is legitimate; adding independent marks reveals no
future physical information.

## FCT3. Pay the change of the original and clipped live profiles

The original U is not silently treated as a Q martingale. Product with
the density D, or the finite-channel jump calculation, gives under Q

    dU_alpha(t,Z_t)=dM_t^Q-L_J U_alpha(t,Z_t)dt,
    L_J U_alpha(t,z)=integral J(w)[U_alpha(t,x,v+w)-U_alpha(t,z)]dw.
                                                               (FCT7)

The original full bracket is integrable under Q by FCT4; the change of
drift is continuous finite variation. Thus the resulting local martingale
M^Q has E_Q[M^Q]_T<=C alpha and is a true square-integrable martingale.
The first-event receiver estimate and ordinary-time path domination pay

    E_Q integral_0^T |L_J U_alpha(t,Z_t)|dt
      <=eta integral_0^T E_Q integral q(w)
            |U_alpha(t,X_t,V_t+w)-I|dw dt
           +eta integral_0^T E_Q|U_alpha(t,Z_t)-I|dt
      <=C alpha.                                      (FCT8)

The finite J integral is absolutely integrable by these same bounds.
In particular no artificial regularization of U is needed to write it.

For the clipped original field, the exact version is

    dF(t,Z_t)=dN_t^Q+dB_t-L_JF(t,Z_t)dt.

Its continuous predictable source B^Q=B-integral L_JF dt obeys

    E_Q TV(B^Q)<=C alpha,
    sup_t E_Q|F(t,Z_t)-I|<=C alpha,
    E_Q integral Gamma_(K-J) F dt<=C alpha.           (FCT9)

The source estimate uses FCT6 and the same binary receiver/prevalue
triangle inequality. The bracket of N^Q is paid by TCR1.4 and FCT4.
All sharp deterministic moduli survive exactly. These are TCR3--4's
conclusions with the globally positive finite J of LSP2.

Consequently any later SFC/NBM live-color use must use the row K-J and
the source B^Q. A further stable-copy subtraction may take A<=lambda/4.
The corresponding O(alpha) source charge must remain in its identity.
The fixed-tag posterior equations themselves still use the immutable I.

## FCT4. Full-observer classification has no discarded clock event

Under Q observe the full pair

    O_h=(X_t+hG_x,V_t+G_v),       0<h<1.

Put S=log(1/h), theta=min(S,1/alpha), and
epsilon=alpha theta/[16(1+sigma)]. For each observed velocity v, the
two original-profile spatial level sets

    {x:F(t,x,v)<=epsilon},   {x:F(t,x,v)>=1-epsilon}

are separated by at least c exp(-theta/4), hence at least c h^(1/4).
This follows directly from the sharp spatial modulus, as in MCT2.
Use the same Borel nearest-level-set classifier with v=O_h^v.

The classifier is correct if the FCT6 receiving deficit is at most
epsilon and |hG_x| is less than one third of the level-set separation.
FCT6, Markov's inequality and the delta moment in FCT2 give

    integral_0^T E_Q Var(I|O_h)dt
      <=C[alpha/epsilon+h^(3delta/4)]
      <=C/theta,
    theta=min(log(1/h),1/alpha),                   (FCT10)

for theta above a fixed constant, with the usual harmless adjustment
at larger h. The possible dependence of G_x and G_v is harmless: the
receiver test uses only its correct marginal, and a union bound handles
the spatial displacement. Time is observed exactly in every posterior.

Thus in the sharp window 1<<S<=1/alpha the global risk is at most C/S;
at finer scales it is at most C alpha. On the diagonal h_alpha=alpha^p,
with any fixed p>0, the lower trace is O(1/log(1/alpha)). The same one
law Q and one channel J are used for all h. No artificial monotonicity
of the macro observation in h is used.

## FCT5. Precise gain and remaining gate

MCT establishes an almost-inverse-logarithmic full macro trace on P by
retaining every original path and paying a cap. FCT establishes the
stronger inverse-logarithmic trace on the explicitly constructed Q by
removing ONE fixed finite channel. TCR/LSP already pay that change of
law and preserve the actual stable lower floor and original sharp color.
The novelty here is the full retained-velocity observation application,
not a new channel-removal theorem or a new compactness partition theorem.

The rate 1/S is still not integrable in dS. It does not by itself pay
SSD3's critical full vertical energy, provide a monotone family as h
varies, or identify a projected debit with a full-phase debit. The
source-sensitive full-phase transfer question remains. All applications
must distinguish P from Q and retain FCT7--9 when using the live profile.

Sources inspected at their exact supporting sections:

- MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, sections 5--7.
- TCR, `../../sharp_profile_testing_channel_removal_20261027a.md`,
  blob `ccecb74f87b8266b7c765b329549250ba84bb4ab`, sections 1--4.
- LSP, `../../limiting_spatial_label_partition_20261027a.md`,
  blob `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, sections 1--3.
- XIH, `../2026-10-28-continuation/position_independent_exact_holder.md`,
  blob `94d5aba1342b871016686e06c4137afea11b685e`, section 4 only for the
  explicitly described channel-preserving realization interface.
- MCT, `copy_full_phase_macro_noise_original_profile_trace.md`,
  blob `de6187d2933f0c5ab344f1c381c3dee87f99bb35`, sections 1--5.

## FCT6. Keep the receiver-deficit distribution: a strong logarithmic budget

There is a stronger conclusion than the pointwise Markov bound in FCT10.
The SAME law Q, the SAME reference pair and the SAME original receiver
deficit work for every h. Define the nonnegative bounded random deficit

    d_t=|F(t,X_t,V_t+G_v)-I|,
    kappa=1/[16(1+sigma)].

For S_0<=S<=1/alpha, keep the bad-event probability in the classifier
argument rather than replacing it by its Markov upper bound. It gives

    R_alpha(t,exp(-S))
       <=P_Q(d_t>kappa alpha S)+C exp(-c S).          (FCT11)

The reference randomness in d_t is integrated together with Q. The
pointwise constant in the noise term is uniform in t. Integrating this
inequality in t and S and applying exact layer cake yields

    integral_(S_0)^(1/alpha) integral_0^T
                    R_alpha(t,exp(-S))dt dS
       <=1/(kappa alpha) integral_0^T E_Q d_t dt
                              +C exp(-c S_0)
       <=C.                                          (FCT12)

Thus the same source estimate gives a STRONG logarithmic-scale risk
budget, not just the weak estimate C/S. Any smaller interval contained
in [S_0,1/alpha], including the polynomial microscopic window, inherits
this bound. No observation monotonicity or dyadic independence is used.

This conclusion alone does NOT give uniform tail tightness as alpha
varies. Its exact tail bound is controlled by

    1/(kappa alpha) integral_0^T
       E_Q[(d_t-kappa alpha S_0)_+
                wedge kappa(1-alpha S_0)]dt
                 +C exp(-c S_0).                    (FCT13)

The known O(alpha) first moment does not make this expression uniformly
small. For example, abstract nonnegative deficits equal to alpha S_alpha
on an event of probability 1/S_alpha, where S_alpha tends to infinity
but alpha S_alpha tends to zero, have mean alpha and a non-tight
logarithmic layer-cake budget. This is a calibration of the estimate,
not an assertion that those deficits occur in the actual sharp family.

There is nevertheless a useful limit statement. Suppose a subsequence
of the tagged Q laws converges in the usual actual-law compactness and
the fixed reference pair has a bounded continuous joint density. This
holds for the triangular SSD3 pair and for an independent product of
nondegenerate stable noises. At every fixed h>0 the two convolved tagged
densities converge in L1(dt dy dz): use tagged state convergence for
almost every t, the bounded continuous convolution kernel, and Scheffe's
lemma with the unchanged tagged masses. The binary risk perspective is
Lipschitz in these two densities, so its time integral converges as well.

Fatou applied to FCT12, since each fixed finite S interval eventually
lies below 1/alpha, gives for that limiting ACTUAL law

    integral_(S_0)^infinity integral_0^T
                      R_limit(t,exp(-S))dt dS<=C.     (FCT14)

For this one limit, the logarithmic tail consequently tends to zero.
This is an iterated compact-limit conclusion, not a uniform-in-alpha
tail estimate and not a diagonal exchange of limits. If a reference
pair lacks the stated smoothing density, this continuity passage needs
its own proof; FCT11--13 themselves do not require it.

The full observed velocity remains essential throughout. FCT12 or
FCT14 must not be transferred to a projected observation without a
separate, quantitatively paid comparison such as the bounded-velocity
broad-channel lemma BVC6. In particular, no original SSD full vertical
energy or natural-characteristic response is asserted paid merely by
writing the logarithmic risk budget.

## FCT7. Reconciliation with the inherited logarithmic and Dini results

After FCT6 was written, exact source recovery showed that limiting Dini
uncertainty and finite binary currents on fixed velocity localizations
were already available through a different, stronger-geometric route.
SCL2.1 bounds logarithmic distance against EVERY same-time subcoupling
of the W(V)-weighted tagged occupations. LDB's hierarchical matching
turns that into a Dini spatial-label uncertainty bound; LDN extends it
to stable noises using only their logarithmic moment. LDB4 explicitly
permits unweighted populations dominated by a fixed multiple of the
weighted one, including genuine fixed-velocity cutoffs. BDC and BSD
already pay the binary coefficient commutator and corresponding finite
quadratic/Shannon information currents for their actual triangular
smoother, with the signed reveal obstruction retained.

The direct SAME-receiver layer cake in FCT11--13 is the useful formulation
here. It gives a uniform prelimit truncated logarithmic budget for a
FULL macro observer on the un-killed Q law without a velocity weight,
receiver radius, or velocity-moment conversion. Its fixed-limit version
has that same full-observer scope. We do not describe the already known
fixed-cutoff Dini spatial uncertainty, or the mere finiteness of binary
currents after such localization, as newly established consequences.
The prior finite-alpha all-subcoupling argument can itself yield various
localized truncated budgets; FCT's claim is the direct global retained-
velocity source formulation, not a first discovery of layer cake or of
logarithmic separation in this research program.

No novelty claim is needed for the validity of FCT11--14. Neither the
old nor the present finite-current statements remove ARE's signed
mixed/revealed boundary cancellation. The precise older sources read
for this reconciliation are:

- SCL, `../2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md`,
  `766c76142ace8a00585203303dc942847864ab49`, sections 1--2 and 5.
- LDB, `../2026-10-28-continuation/rank_log_transport_dini_label_blur.md`,
  `77bbb229a15e1a8fba87e97ccff2d449c7209c28`, sections 1--4.
- LDN, `../2026-10-28-continuation/rank_log_transport_dini_noise_extension.md`,
  `4edb8c5cea96a4e51bebc82d3a9669dc273392f8`, sections 1--2.
- BDC, `../2026-10-28-continuation/row_binary_dini_commutator.md`,
  `194f213fa829d6d1ce9edbb10fbb0aae07b642ec`, sections 1--6.
- BSD, `../2026-10-28-continuation/row_binary_shannon_dini_interface.md`,
  `ca96985393c1a2d8a17ab3f3d6b46e28175bf24c`, sections 1 and 3--6.
