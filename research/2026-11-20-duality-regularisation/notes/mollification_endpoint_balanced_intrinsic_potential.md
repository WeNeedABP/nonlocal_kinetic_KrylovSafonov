# An endpoint-balanced intrinsic potential retains the full critical mark energy

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **EBI34**, fractional-weight revision.
Status: exact conditional bridge potential and same-source entropy
completion. Its additional action debit has bounded original-mark
multiplicity. The remaining critical base-overlap term is explicit.

## E1. Exact inputs and the bounded submartingale

Use IGS34 v2,
`mollification_intrinsic_gradient_and_tagged_score.md`, exact blob
**f75baf32db7ed17a75e6ca5dc36a85a74a5062d6**, and WIP34,
**762507c03b4ff3628613fb9b3a39697ed9130a1c**, with its independent audit
**f7e46e5b933fada1ef232dee86adf041f929e923**. RGT34's same-parent
physical transfer is **5ef555784a4c9e931ff6b33cbfbfe58f4a7588c7**,
audited at **864a25ad460c84e720e6ce50721444fcc237cba9**.

Fix one actual residual PMG bridge, its incoming history and original
Q. All conditional expectations in this note belong to THAT actual
tilted Brownian law and its full bridge past. The permitted future
residual observer is retained as a fixed independent parameter.

IGS constructs a uniformly bounded scalar process Z_s with

    Z_0=0,    dZ_s=K_s ds+xi_s.dW_s,
    K_s>=0,   |xi_s|^2<=Cxi K_s,   |Z_s|<=K0,       (E1)

and, for a structural c_intr>0,

    K_s>=c_intr[||grad J_s||^2+
                     ||J_s-I||^2/(1-s)+|b_s|^2].    (E2)

The explicit IGS formula is

    Z_s=||J_s-I||^2-||J_0-I||^2
          +c[(1-s)|b_s|^2+4log(h_s(B_s)/h_0(0))],
                                          c>2Lambda_J.

Bounded submartingale convergence gives a bounded almost-sure and L1
terminal value. BIE's terminal L2 identities identify it as

    Z_1=-||J_0-I||^2+4c log[f(B_1)/h_0(0)].         (E3)

Indeed both ||J_s-I||^2 and (1-s)|b_s|^2 tend to zero in L1, while
the bounded density martingale h_s(B_s) converges to f(B_1). This
identification makes no pointwise terminal differentiability claim.
It also gives E Z_1=E int_0^1 K_s ds>=0.

## E2. The entropic endpoint corrector

Choose a fixed rho>0 and define the bounded positive Doob martingale

    L_s=E[exp(rho Z_1)|F_s],
    c_ent=(1/rho)log L_0.                            (E4)

Here `0<=c_ent<=K0`, by Jensen, E Z_1>=0, and boundedness of Z_1.
For s<1 this martingale has a smooth conditional heat-ratio version
and satisfies

    d log L_s=ell_s.dW_s-(1/2)|ell_s|^2 ds.          (E5)

For the explicit E3 terminal variable, L_s is a constant multiple of
`P_(1-s)(f^(1+4c rho))(B_s)/P_(1-s)f(B_s)`; its positive bounds and
martingale identity are therefore on the original f-tilted law.
No new endpoint tilt is substituted for that law.

Define

    P_s=Z_s-(1/rho)log L_s+(1-s)c_ent,
    Kbar_s=K_s+|ell_s|^2/(2rho),
    xibar_s=xi_s-ell_s/rho.                          (E6)

Then BOTH actual physical faces are exactly zero,

    P_0=P_1=0,

and the complete differential is

    dP_s=(Kbar_s-c_ent)ds+xibar_s.dW_s.              (E7)

Moreover |P_s|<=3K0 and

    |xibar_s|^2<=Cbar Kbar_s,
    Cbar=max(2Cxi,4/rho).                           (E8)

The endpoint cancellation is pathwise after the bounded martingale
limits, not merely a zero expectation. The nonnegative Kbar contains
all of the intrinsic derivative and critical coefficient energy E2.

This corrector is the reason a factor vanishing with q need not be
placed in front of the positive critical energy. Its price is the
bounded, exactly retained constant c_ent in E7.

## E3. A constant full-mark weight and the actual feature equation

Let c0>0 be the future-clock Schur quantity, choose gamma>a, and put

    w_Q=[Q/(Q+c0)]^gamma.                           (E9)

The application to the natural-row resolvent uses a structural
`a<gamma<1`. The calculations below apply to every fixed gamma>a;
their constants retain gamma, and need not stay bounded as gamma
decreases to a. The earlier gamma=1 source is preserved exactly as
`versions/mollification_endpoint_balanced_intrinsic_potential_804ad10.md`,
blob **804ad10172b417a79662acfbe2fb0807fb2f314d**.

Unlike q/(q+c0), w_Q stays constant through the entire mark. For the
actual arithmetic height U_i>=1 set

    g_i=U_i^(-p),
    gtilde_i=g_i exp(epsilon w_Q P_s).               (E10)

Both physical faces remain the ORIGINAL feature exactly. The interior
densities and their Hellinger first variations are comparable to the
original ones with factors exp(plus/minus 3epsilon K0).

Write `dU_i=zeta_i.dW`, a_i=zeta_i/U_i, and

    m_i=-p a_i+epsilon w_Q xibar_s,
    L_i=(p/2)|a_i|^2+epsilon w_Q Kbar_s.

The exact scalar differential is

    dgtilde_i/gtilde_i
      =m_i.dW_s+
          [(1/2)|m_i|^2+L_i-epsilon w_Q c_ent]ds,   (E11)
    |m_i|^2<=(2p+epsilon Cbar)L_i.                  (E12)

For 0<delta<1 let

    chi=(2p+epsilon Cbar)/
                 [2p+epsilon Cbar+2(1-delta)]<1.

Exactly as in WIP, the drift is at least

    gtilde_i|m_i|^2/(2chi)
      +[delta exp(epsilon w_Q P_s)/(p+1)] B_i
      +delta epsilon w_Q gtilde_i Kbar_s
      -epsilon K0 w_Q gtilde_i,                     (E13)

where B_i is the TRUE original arithmetic-height convex curvature.
The first term source-completes the observed current. The second is
an actual original-source reserve. The third retains, in particular,

    c_intr delta epsilon [Q/(Q+c0)]^gamma
        (||grad J||^2+||J-I||^2/(1-s)+|b|^2)         (E14)

weighted by the actual gtilde and its actual output first variation.
Every coefficient displayed in E14 is necessary and retained.

Applying the same observed Hellinger calculation as WIP P11 leaves
its positive Fisher for a suitable fixed b depending on chi, its
EXACT signed matrix-divergence remainder, the two source reserves in
E13, and only the new debit

    epsilon K0 w_Q Etilde ds.                        (E15)

The signed matrix term is not discarded or bounded by the unweighted
BIE budget. No physical between-mark transport, full original height
mean, finite entrance, or age face has changed, since E10 agrees with
the original features on all those faces.

## E4. The new debit has bounded physical Gaussian multiplicity

RGT18 gives on the SAME original parent and base observer

    Etilde<=exp(3epsilon K0) C_*
                      [(p+1)E_base+A_G(m(s)Q)],     (E16)

where A_G is FCH's full finite common-Gaussian action and
`m_min<=m(s)<=m_max` is the exact RGT scale factor. Changing original
Q to Q'=m(s)Q in the positive action part of E15 gives the weight

    w_ent(Q',c0)=int_0^1 m(s)^a [Q'/(Q'+m(s)c0)]^gamma ds
                                      <=m_max^a.    (E17)

There is no logarithmic multiplicity. The base part is

    int nu_a(dQ) [Q/(Q+c0)]^gamma
                     =c_a B(gamma-a,a)c0^(-a).    (E18)

Here B denotes the Euler beta function. Indeed, after Q=c0 x,
the scalar integral is `int_0^infinity x^(gamma-a-1)/(1+x)^gamma dx`.
Its convergence at zero uses exactly gamma>a. The gamma=1 case is
`pi/sin(pi a)` as before.

Consequently the complete added adverse term, after its original
Palm integration at fixed future clock, is bounded by a structural
constant times

    epsilon K0 exp(3epsilon K0) C_*
       [(p+1)c0^(-a)E_base+int nu_a(dQ')A_G(Q')].    (E19)

The original common-Gaussian branch coefficient c is still present
in FCH's favorable action. Choosing epsilon small pays the action
part of E19 using a prescribed small fraction of that SAME action.
Its base term remains correlated with the observer. An applicable
Poisson association or native age-weight argument must be stated
separately before that term is absorbed. If epsilon is chosen to
depend on native parameters, E14 retains that same epsilon; its
coercivity is not silently treated as uniform.

## E5. Precise gain over the first intrinsic potential

WIP/IGS had the actual critical reserve multiplied by q/(q+c0), which
vanishes near the endpoint. EBI replaces it by [Q/(Q+c0)]^gamma, preserves
both mark faces by an explicit entropic endpoint corrector, and still
pays its new action debit with bounded multiplicity. This is a genuine
actual-source estimate of the full critical within-row coefficient
energy, including its endpoint region.

The frozen scalar theta_j/Q and arbitrary incoming-row covariance
remain separate. A square intrinsic reserve alone also does not pay
a signed linear Hessian residual without an additional argument.
The fractional exponent also matches NWR34's natural-clock resolvent
weight (`root_natural_clock_resolvent_and_fractional_weight.md`, exact
blob **21e0484631d5216766e826dd559df0c9dcd269f3**). That scalar theorem
does not identify moving source/output tests across marks. Any proposed
transfer from initial row coherence to E14 must still retain those
actual weights and the original Q measure.
